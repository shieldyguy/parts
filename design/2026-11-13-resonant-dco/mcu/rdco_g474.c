/* rdco_g474.c -- the STM32G474's side of the eight-voice resonant DCO.
 *
 * NOT RUN ON HARDWARE. It compiles against ST's device header
 * (mcu/build.sh), and the parts that decide things (the divisor table, the
 * servo) are run against the SPICE circuit on a PC. The register writes in
 * this file have been checked against names and comments in ST's headers and
 * the pin functions against the datasheet (mcu/pins.py), not against a chip.
 *
 * What the microcontroller does, and none of it is audio:
 *
 *   pitch      eight timers, one per voice. Period = (PSC+1)*(ARR+1) ticks of
 *              170 MHz, whole numbers from note_table.h. Channel 1 of each
 *              makes the reset pulse at the start of every period.
 *   levels     three DAC outputs, each shared by the eight voices through a
 *              multiplexer and a hold capacitor per voice: frequency,
 *              resonance, lp reset level. TIM20 and three DMA channels run
 *              the refresh with no code in the loop: 5 us a voice, 40 us a
 *              frame. A fourth level, the bp reset level, is one DAC through
 *              one of the chip's op amps and is the same for all voices.
 *   tuning     one voice at a time is switched to two comparators. TIM2,
 *              restarted by that voice's reset pulse, captures when lp and bp
 *              cross thresholds set by DAC3. servo.c turns the captures into
 *              corrections to that voice's frequency and resonance codes.
 */
#include <math.h>
#include <stdint.h>
#include "stm32g474xx.h"
#include "note_table.h"
#include "pinmap.h"
#include "servo.h"

#define NVOICE          8
#define DAC_CENTRE      2048        /* VREF+/2: the level the wave swings about */
/* lp's reset level, V from the centre. Negative: lp is put on the bottom of
 * its swing (README, "Which way up"). LEVEL_FULL is what the evidence was run
 * at. LEVEL_SAFE is the largest level at which the sine still holds 1 % with
 * either integrator's LM13700 at its datasheet offset limit
 * (evidence/tolerance.py). rdco_note_on() clamps to LEVEL_LIMIT: set it to
 * LEVEL_SAFE to trade 1.8 dB of output for that cover. */
#define LEVEL_FULL      (-0.80f)
#define LEVEL_SAFE      (-0.65f)
#define LEVEL_LIMIT     LEVEL_FULL
#define VREFP           2.048f      /* VREFBUF */
#define RELEASE_EXTRA   4u          /* ticks: reset switch opening + comparator delay */
#define SLOT_TICKS      850u        /* 5 us of 170 MHz */
#define STROBE_TICKS    255u        /* 1.5 us the multiplexers are closed */

typedef struct {
    TIM_TypeDef *tim;
    pin_t pin;
    uint8_t has_moe;                /* timers with a main-output-enable bit */
} voice_hw_t;

static const voice_hw_t voice_hw[NVOICE] = {
    {TIM1,  PIN_RESET1, 1}, {TIM3,  PIN_RESET2, 0}, {TIM4,  PIN_RESET3, 0}, {TIM5,  PIN_RESET4, 0},
    {TIM8,  PIN_RESET5, 1}, {TIM15, PIN_RESET6, 1}, {TIM16, PIN_RESET7, 1}, {TIM17, PIN_RESET8, 1},
};

typedef struct {
    uint8_t note;                   /* MIDI note the timer is on */
    uint8_t sounding;
    float level;                    /* lp reset level from the centre, V; negative in use */
    float ratio;                    /* resonant frequency / pitch; 1 = the sine */
    float damp;                     /* 1/Q asked for; 0 = the sine */
    servo_state_t servo;
} voice_t;

static voice_t voice[NVOICE];

/* What the servo has learned: for each voice and note, the frequency code
 * that makes the pair turn at that note's pitch, and the resonance code at
 * which the ring neither gains nor loses. 0 = not learned yet. */
static uint16_t cal_f[NVOICE][128];
static uint16_t cal_q[NVOICE][128];

/* The refresh tables the DMA channels walk round. Entry k is written to the
 * DACs and the address lines just after voice k-1's capacitors are let go,
 * and voice k's are connected at the start of the next slot. */
static uint32_t cv_addr[NVOICE];    /* GPIOC BSRR words: address of voice k */
static uint32_t cv_fq[NVOICE];      /* DAC1 DHR12RD: frequency | resonance << 16 */
static uint32_t cv_lvl[NVOICE];     /* DAC2 DHR12R1: lp reset level */

/* ------------------------------------------------------------------ pins */

static GPIO_TypeDef *port_of(pin_t p)
{
    return (GPIO_TypeDef *)(GPIOA_BASE + 0x400u * p.port);
}

static void pin_setup(pin_t p)
{
    GPIO_TypeDef *g = port_of(p);
    uint32_t mode = (p.af == 0xFF) ? 3u : (p.af == 0xFE) ? 1u : 2u;   /* analog, output, alternate */
    g->MODER = (g->MODER & ~(3u << (2 * p.pin))) | (mode << (2 * p.pin));
    g->OSPEEDR |= 3u << (2 * p.pin);
    if (mode == 2u) {
        uint32_t i = p.pin >> 3, s = 4u * (p.pin & 7u);
        g->AFR[i] = (g->AFR[i] & ~(15u << s)) | ((uint32_t)p.af << s);
    }
}

static void pin_write(pin_t p, int high)
{
    port_of(p)->BSRR = high ? (1u << p.pin) : (1u << (p.pin + 16));
}

/* ----------------------------------------------------------------- clock */

static void clock_init(void)
{
    volatile uint32_t i;
    RCC->APB1ENR1 |= RCC_APB1ENR1_PWREN;
    PWR->CR5 &= ~PWR_CR5_R1MODE;                    /* range 1 boost, for 170 MHz */
    PWR->CR3 |= PWR_CR3_UCPD_DBDIS;                 /* PB4 and PB6 are reset outputs, not USB-PD CC pins */
    FLASH->ACR = (FLASH->ACR & ~FLASH_ACR_LATENCY) | FLASH_ACR_LATENCY_4WS;
    RCC->CR |= RCC_CR_HSEON;                        /* X322516MLB4SI, 16 MHz */
    while (!(RCC->CR & RCC_CR_HSERDY)) { }
    /* 16 MHz / 4 * 85 / 2 = 170 MHz */
    RCC->PLLCFGR = RCC_PLLCFGR_PLLSRC_HSE | (3u << RCC_PLLCFGR_PLLM_Pos)
                 | (85u << RCC_PLLCFGR_PLLN_Pos) | RCC_PLLCFGR_PLLREN;
    RCC->CR |= RCC_CR_PLLON;
    while (!(RCC->CR & RCC_CR_PLLRDY)) { }
    RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_HPRE) | RCC_CFGR_HPRE_DIV2;   /* step up through half speed */
    RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_SW) | RCC_CFGR_SW_PLL;
    while ((RCC->CFGR & RCC_CFGR_SWS) != RCC_CFGR_SWS_PLL) { }
    for (i = 0; i < 200; i++) { }
    RCC->CFGR &= ~RCC_CFGR_HPRE;

    RCC->AHB2ENR |= RCC_AHB2ENR_GPIOAEN | RCC_AHB2ENR_GPIOBEN | RCC_AHB2ENR_GPIOCEN
                  | RCC_AHB2ENR_DAC1EN | RCC_AHB2ENR_DAC2EN | RCC_AHB2ENR_DAC3EN | RCC_AHB2ENR_DAC4EN;
    RCC->AHB1ENR |= RCC_AHB1ENR_DMA1EN | RCC_AHB1ENR_DMAMUX1EN;
    RCC->APB1ENR1 |= RCC_APB1ENR1_TIM2EN | RCC_APB1ENR1_TIM3EN | RCC_APB1ENR1_TIM4EN | RCC_APB1ENR1_TIM5EN;
    RCC->APB2ENR |= RCC_APB2ENR_TIM1EN | RCC_APB2ENR_TIM8EN | RCC_APB2ENR_TIM15EN | RCC_APB2ENR_TIM16EN
                  | RCC_APB2ENR_TIM17EN | RCC_APB2ENR_TIM20EN | RCC_APB2ENR_SYSCFGEN;
}

/* --------------------------------------------------------------- voices */

/* Load a note. PSC, ARR and CCR1 are all buffered and all change together
 * at the timer's next overflow, so the period in progress finishes whole. */
static void voice_load(int v, int note)
{
    TIM_TypeDef *t = voice_hw[v].tim;
    const note_div_t *d = &note_div[note & 127];
    t->PSC = d->psc;
    t->ARR = d->arr;
    t->CCR1 = d->ccr;
    voice[v].note = (uint8_t)(note & 127);
}

static void voice_timer_init(int v)
{
    TIM_TypeDef *t = voice_hw[v].tim;
    pin_setup(voice_hw[v].pin);
    t->CR1 = TIM_CR1_ARPE;
    t->CCMR1 = (6u << TIM_CCMR1_OC1M_Pos) | TIM_CCMR1_OC1PE;    /* PWM 1: high from 0 to CCR1 */
    t->CCER = TIM_CCER_CC1E;
    if (voice_hw[v].has_moe)
        t->BDTR = TIM_BDTR_MOE;
    voice_load(v, 69);
    t->EGR = TIM_EGR_UG;                                        /* take the first values now */
    t->CR1 |= TIM_CR1_CEN;
}

/* -------------------------------------------- control voltages, refresh */

static void cv_write(int v, int code_f, int code_q, int code_l)
{
    cv_fq[v] = ((uint32_t)code_f & 0xFFFu) | (((uint32_t)code_q & 0xFFFu) << 16);
    cv_lvl[v] = (uint32_t)code_l & 0xFFFu;
}

static void dma_circular(DMA_Channel_TypeDef *ch, DMAMUX_Channel_TypeDef *mux, uint32_t request,
                         volatile uint32_t *reg, uint32_t *table)
{
    mux->CCR = request;
    ch->CPAR = (uint32_t)reg;
    ch->CMAR = (uint32_t)table;
    ch->CNDTR = NVOICE;
    ch->CCR = DMA_CCR_DIR | DMA_CCR_CIRC | DMA_CCR_MINC | DMA_CCR_MSIZE_1 | DMA_CCR_PSIZE_1 | DMA_CCR_EN;
}

static void cv_init(void)
{
    int k;
    pin_setup(PIN_CV_FREQ); pin_setup(PIN_CV_RES); pin_setup(PIN_CV_LEVEL);
    pin_setup(PIN_CV_A0); pin_setup(PIN_CV_A1); pin_setup(PIN_CV_A2);
    pin_setup(PIN_CV_STROBE);
    for (k = 0; k < NVOICE; k++) {
        /* set the address bits that are 1 in k, clear the others */
        uint32_t set = (uint32_t)k << PIN_CV_A0.pin;
        cv_addr[k] = set | ((~set & (7u << PIN_CV_A0.pin)) << 16);
        cv_write(k, DAC_CENTRE, 3695, DAC_CENTRE);
    }
    /* DAC1 and DAC2 on their pins through their buffers; above 160 MHz the
     * DACs want HFSEL = 2 */
    DAC1->MCR = DAC_MCR_HFSEL_1;
    DAC1->CR = DAC_CR_EN1 | DAC_CR_EN2;
    DAC2->MCR = DAC_MCR_HFSEL_1;
    DAC2->CR = DAC_CR_EN1;

    /* TIM20: one slot per period. Channel 2 holds the multiplexers closed
     * for the first 1.5 us (PWM mode 2: low below CCR2, and the enable pin is
     * active low). 100 ns after they open, compare events fetch the next
     * voice's address and DAC words; the DACs have 3.4 us to settle. */
    TIM20->PSC = 0;
    TIM20->ARR = SLOT_TICKS - 1u;
    TIM20->CCR2 = STROBE_TICKS;
    TIM20->CCR1 = STROBE_TICKS + 17u;
    TIM20->CCR3 = STROBE_TICKS + 18u;
    TIM20->CCR4 = STROBE_TICKS + 19u;
    TIM20->CCMR1 = (7u << TIM_CCMR1_OC2M_Pos);
    TIM20->CCER = TIM_CCER_CC2E;
    TIM20->BDTR = TIM_BDTR_MOE;
    TIM20->DIER = TIM_DIER_CC1DE | TIM_DIER_CC3DE | TIM_DIER_CC4DE;
    dma_circular(DMA1_Channel1, DMAMUX1_Channel0, 86u /* TIM20_CH1 */, &GPIOC->BSRR, cv_addr);
    dma_circular(DMA1_Channel2, DMAMUX1_Channel1, 88u /* TIM20_CH3 */, &DAC1->DHR12RD, cv_fq);
    dma_circular(DMA1_Channel3, DMAMUX1_Channel2, 89u /* TIM20_CH4 */, &DAC2->DHR12R1, cv_lvl);
    TIM20->EGR = TIM_EGR_UG;
    TIM20->CR1 = TIM_CR1_CEN;
}

/* --------------------------------------------------- the measuring head */

static void meas_init(void)
{
    pin_setup(PIN_MEAS_LP); pin_setup(PIN_MEAS_BP); pin_setup(PIN_MEAS_RST);
    pin_setup(PIN_MEAS_A0); pin_setup(PIN_MEAS_A1); pin_setup(PIN_MEAS_A2);
    pin_setup(PIN_LEVEL2);

    /* DAC3 feeds the comparators, DAC4 channel 1 feeds op amp 4: both stay
     * inside the chip (mode 3: no pin, no buffer) */
    DAC3->MCR = DAC_MCR_HFSEL_1 | (3u << DAC_MCR_MODE1_Pos) | (3u << DAC_MCR_MODE2_Pos);
    DAC3->CR = DAC_CR_EN1 | DAC_CR_EN2;
    DAC4->MCR = DAC_MCR_HFSEL_1 | (3u << DAC_MCR_MODE1_Pos);
    DAC4->CR = DAC_CR_EN1;
    DAC4->DHR12R1 = DAC_CENTRE;                                 /* bp reset level: the centre */

    /* op amp 4 as a follower of DAC4 channel 1, out on PB12 */
    OPAMP4->CSR = OPAMP_CSR_VPSEL | OPAMP_CSR_VMSEL | OPAMP_CSR_HIGHSPEEDEN | OPAMP_CSR_OPAMPxEN;

    /* COMP1: lp against DAC3 channel 1. COMP2: bp against DAC3 channel 2.
     * + inputs on their first pins (PA1, PA7), no hysteresis. */
    COMP1->CSR = COMP_CSR_INMSEL_2 | COMP_CSR_EN;
    COMP2->CSR = COMP_CSR_INMSEL_2 | COMP_CSR_EN;

    /* TIM2: free-running at 170 MHz, restarted by the measured voice's reset
     * pulse on ETR. Input 1 is COMP1 (lp): capture 1 its rise, capture 2 its
     * fall. Input 4 is COMP2 (bp): capture 4 its rise, capture 3 its fall. */
    TIM2->PSC = 0;
    TIM2->ARR = 0xFFFFFFFFu;
    TIM2->TISEL = TIM_TISEL_TI1SEL_0 | TIM_TISEL_TI4SEL_1;
    TIM2->CCMR1 = (1u << TIM_CCMR1_CC1S_Pos) | (2u << TIM_CCMR1_CC2S_Pos);
    TIM2->CCMR2 = (2u << TIM_CCMR2_CC3S_Pos) | (1u << TIM_CCMR2_CC4S_Pos);
    TIM2->CCER = TIM_CCER_CC1E | TIM_CCER_CC2E | TIM_CCER_CC2P
               | TIM_CCER_CC3E | TIM_CCER_CC3P | TIM_CCER_CC4E;
    TIM2->SMCR = TIM_SMCR_TS_0 | TIM_SMCR_TS_1 | TIM_SMCR_TS_2 | TIM_SMCR_SMS_2;   /* ETR resets the count */
    TIM2->CR1 = TIM_CR1_CEN;
}

static void meas_select(int v)
{
    pin_write(PIN_MEAS_A0, v & 1);
    pin_write(PIN_MEAS_A1, v & 2);
    pin_write(PIN_MEAS_A2, v & 4);
}

static uint16_t volts_to_code(float v)
{
    float c = v * (4096.0f / VREFP) + 0.5f;
    return (uint16_t)(c < 0.0f ? 0.0f : (c > 4095.0f ? 4095.0f : c));
}

/* Wait until the measured voice is between 60 % and 85 % of the way through
 * a period, then read the four captures in one go. Early edges are from this
 * period, late ones from the period before; in steady state they agree.
 * A capture register keeps its old value when no new edge comes, so the
 * capture flags (cleared by meas_arm) say which of the four are fresh; a
 * stale one is returned as 0, "no such edge". Returns 0 if the read ran past
 * the window and has to be done again. */
static int meas_read(uint32_t period, uint32_t *lp_rise, uint32_t *lp_fall,
                     uint32_t *bp_rise, uint32_t *bp_fall)
{
    uint32_t lo = period / 20u * 12u, hi = period / 20u * 17u, sr, c;
    do { c = TIM2->CNT; } while (c < lo || c > hi);
    sr = TIM2->SR;                              /* before the registers: reading them clears the flags */
    *lp_rise = TIM2->CCR1; *lp_fall = TIM2->CCR2;
    *bp_fall = TIM2->CCR3; *bp_rise = TIM2->CCR4;
    c = TIM2->CNT;
    if (!(sr & TIM_SR_CC1IF)) *lp_rise = 0;
    if (!(sr & TIM_SR_CC2IF)) *lp_fall = 0;
    if (!(sr & TIM_SR_CC3IF)) *bp_fall = 0;
    if (!(sr & TIM_SR_CC4IF)) *bp_rise = 0;
    return c >= lo && c <= period / 20u * 19u;
}

/* Let one whole period of the measured voice go by. */
static void meas_wait_period(void)
{
    uint32_t last = TIM2->CNT, now;
    for (;;) {
        now = TIM2->CNT;
        if (now < last) return;                 /* the count was restarted */
        last = now;
    }
}

/* Forget every capture so far. */
static void meas_arm(void)
{
    TIM2->SR = 0;
}

/* One measurement of voice v: eight periods, as tools/bench.py does it. */
static void meas_voice(int v, servo_result_t *r)
{
    voice_t *vc = &voice[v];
    const note_div_t *d = &note_div[vc->note];
    servo_setup_t su;
    servo_capture_t c;
    uint32_t lr, lf, br, bf;
    float l2 = (float)DAC_CENTRE * (VREFP / 4096.0f);
    int i;

    /* A level under the centre puts lp on the bottom of its swing instead of
     * the top. Everything is then the same upside down: thresholds go on the
     * other side and rising and falling captures change places. */
    float up = (vc->level >= 0.0f) ? 1.0f : -1.0f;

    su.period = ((uint32_t)d->psc + 1u) * ((uint32_t)d->arr + 1u);
    su.release = (uint32_t)d->ccr * ((uint32_t)d->psc + 1u) + RELEASE_EXTRA;
    su.level = up * vc->level;
    servo_thresholds(&su, vc->servo.wide);
    meas_select(v);
    DAC3->DHR12R1 = volts_to_code(l2 + vc->level - up * su.d_lp);
    for (i = 0; i < 4; i++) {
        static const float sign[4] = {1.0f, 1.0f, -1.0f, -1.0f};
        float dd = (i == 0 || i == 3) ? su.d2 : su.d1;
        DAC3->DHR12R2 = volts_to_code(l2 + up * sign[i] * dd);
        do {
            meas_wait_period();                 /* threshold settles in what is left of this period */
            meas_arm();                         /* the next whole period is the one measured */
            meas_wait_period();
        } while (!meas_read(su.period, &lr, &lf, &br, &bf));   /* read in the period after */
        if (up < 0.0f) {
            uint32_t x;
            x = lr; lr = lf; lf = x;
            x = br; br = bf; bf = x;
        }
        if (i == 0) { c.hi2_fall = bf; }
        if (i == 1) { c.hi1_rise = br; c.hi1_fall = bf; }
        if (i == 2) { c.lo1_fall = bf; c.lo1_rise = br; }
        if (i == 3) { c.lo2_fall = bf; c.lp_fall = lf; c.lp_rise = lr; }
    }
    servo_measure(&su, &c, r);
}

/* ------------------------------------------------------------ the voices */

static int code_for_level(float level)
{
    return (int)volts_to_code((float)DAC_CENTRE * (VREFP / 4096.0f) + level);
}

/* Frequency code for a pitch `semis` semitones from note 0, from what has
 * been learned; straight-line between the two nearest learned notes. */
static int code_for_pitch(int v, float semis)
{
    int a, b, n = (int)semis;
    if (n < 0) n = 0;
    if (n > 126) n = 126;
    for (a = n; a > 0 && !cal_f[v][a]; a--) { }
    for (b = n + 1; b < 127 && !cal_f[v][b]; b++) { }
    if (!cal_f[v][a] || !cal_f[v][b])
        return voice[v].servo.code_f;
    return (int)((float)cal_f[v][a] + ((float)cal_f[v][b] - (float)cal_f[v][a]) * (semis - (float)a) / (float)(b - a) + 0.5f);
}

static void voice_apply(int v)
{
    voice_t *vc = &voice[v];
    int cf = vc->servo.code_f, cq = vc->servo.code_q;
    if (vc->ratio != 1.0f || vc->damp != 0.0f) {
        /* resonant setting: off the learned table, no servo */
        cf = code_for_pitch(v, (float)vc->note + 12.0f * log2f(vc->ratio));
        cq = (cal_q[v][vc->note] ? cal_q[v][vc->note] : vc->servo.code_q)
           + (int)(vc->damp / vc->servo.q_per_code);            /* q_per_code is negative */
    }
    cv_write(v, cf, cq, vc->sounding ? code_for_level(vc->level) : DAC_CENTRE);
}

void rdco_note_on(int v, int note, float level)
{
    voice_t *vc = &voice[v];
    voice_load(v, note);
    if (level < LEVEL_LIMIT)
        level = LEVEL_LIMIT;
    vc->level = level;
    vc->sounding = 1;
    if (cal_f[v][note]) {
        vc->servo.code_f = cal_f[v][note];
        vc->servo.code_q = cal_q[v][note];
    }
    vc->servo.have_last_f = vc->servo.have_last_d = 0;
    voice_apply(v);
}

void rdco_note_off(int v)
{
    voice[v].sounding = 0;
    voice_apply(v);
}

void rdco_set_resonance(int v, float ratio, float damp)
{
    voice[v].ratio = ratio;
    voice[v].damp = damp;
    voice_apply(v);
}

/* Call this round and round. Each call measures one sounding voice that is
 * set to the plain sine and trims it. */
void rdco_service(void)
{
    static int v;
    servo_result_t r;
    voice_t *vc;
    v = (v + 1) % NVOICE;
    vc = &voice[v];
    if (!vc->sounding || vc->ratio != 1.0f || vc->damp != 0.0f || fabsf(vc->level) < 0.05f)
        return;
    meas_voice(v, &r);
    servo_step(&vc->servo, &r);
    if (vc->servo.locked) {
        cal_f[v][vc->note] = (uint16_t)vc->servo.code_f;
        cal_q[v][vc->note] = (uint16_t)vc->servo.code_q;
    }
    voice_apply(v);
}

void rdco_init(void)
{
    int v;
    clock_init();
    pin_setup(PIN_BOOST_EN); pin_setup(PIN_MUTE);
    pin_write(PIN_MUTE, 1);
    pin_write(PIN_BOOST_EN, 1);
    /* VREF+ from the internal buffer at 2.048 V (VRS = 0), which holds down
     * to VDDA = 2.4 V: every level in the instrument is a fraction of it */
    VREFBUF->CSR = VREFBUF_CSR_ENVR;
    while (!(VREFBUF->CSR & VREFBUF_CSR_VRR)) { }
    for (v = 0; v < NVOICE; v++) {
        voice[v].ratio = 1.0f;
        voice[v].damp = 0.0f;
        voice[v].level = LEVEL_LIMIT;           /* below the centre: see the README */
        /* starting guesses; the servo learns the converter's real slope */
        servo_init(&voice[v].servo, DAC_CENTRE, 3585, 0.0025f, -0.00031f);
        voice_timer_init(v);
    }
    cv_init();
    meas_init();
}

int main(void)
{
    rdco_init();
    rdco_note_on(0, 69, LEVEL_LIMIT);
    pin_write(PIN_MUTE, 0);
    for (;;)
        rdco_service();
}
