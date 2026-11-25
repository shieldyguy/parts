/* servo.h -- keeping one voice's analog pair on the timer's pitch.
 *
 * The timer holds the pitch. The pair of integrators only has to turn once per
 * period and neither gain nor lose on the way, or the reset shows up as
 * distortion. Nothing analog holds it there (the exponential converter drifts,
 * the integrators have a little loss), so the microcontroller measures each
 * voice while it plays and trims two DAC codes: frequency and resonance.
 *
 * It measures with two comparators and a free-running timer that the voice's
 * reset pulse restarts, so every capture is "ticks since the reset edge".
 *
 * The bp comparator finds how long a whole turn takes. bp leaves its reset
 * level going down, and comes back down to it from above as the turn closes.
 * Its threshold is stepped through four values over successive periods,
 * d2 and d1 over the reset level, d1 and d2 under it:
 *       hi2_fall, hi1_fall   bp on its way back down, just before the turn closes
 *       lo1_fall, lo2_fall   bp on its way down, just after the reset lets go
 *       hi1_rise, lo1_rise   bp coming up through the same thresholds, half a turn in
 * lo1_fall to hi1_fall is a whole turn less 2*d1 of bp's travel, and the two
 * d2 crossings say how fast bp is travelling there. Nothing about the size of
 * the wave, where its centre sits, what the switch left on the capacitor when
 * it opened, the comparator's offset or its delay enters: it is one
 * comparator timing one waveform against thresholds a known distance apart.
 *
 * The lp comparator finds the damping. Its threshold stays d_lp under lp's
 * reset level:
 *       lp_fall   lp leaves its level after the reset lets go
 *       lp_rise   lp climbs back to it at the end of the turn
 * If the ring loses, lp climbs back later than it left; that asymmetry is the
 * damping. The bp times also give the tilt of the start point (whether the
 * reset catches lp exactly at its peak), which would otherwise be mistaken
 * for damping.
 *
 * This file is plain C with no hardware in it. tools/bench.py drives it
 * against the SPICE circuit; mcu/rdco_g474.c drives it on the STM32G474.
 */
#ifndef SERVO_H
#define SERVO_H
#include <stdint.h>

typedef struct {
    uint32_t period;    /* reset to reset, ticks of the capture clock */
    uint32_t release;   /* reset edge to the integrators being let go, as the
                           comparators see it: pulse width + switch + comparator */
    float level;        /* lp reset level above the centre, V */
    float d_lp;         /* lp threshold = level - d_lp, V */
    float d1, d2;       /* bp thresholds = bp reset level +-d1 and +-d2, V; d2 > d1 */
} servo_setup_t;

typedef struct {        /* ticks since the reset edge; 0 = no such edge that period */
    uint32_t lp_fall, lp_rise;
    uint32_t hi2_fall;              /* bp threshold d2 over its reset level */
    uint32_t hi1_rise, hi1_fall;    /* d1 over */
    uint32_t lo1_fall, lo1_rise;    /* d1 under */
    uint32_t lo2_fall;              /* d2 under */
} servo_capture_t;

typedef struct {
    float detune;       /* (resonant frequency - pitch) / pitch */
    float damp;         /* 1/Q left in the ring; negative = it grows */
    float phi;          /* tilt of the start point, rad */
    uint8_t have_f;     /* detune is a measurement (else a bound: see flags) */
    uint8_t have_d;     /* damp is a measurement */
    uint8_t slow;       /* the turn was nowhere near closing: raise frequency */
    uint8_t lossy;      /* lp never climbed back to its threshold: cut damping */
} servo_result_t;

typedef struct {
    int32_t code_f;     /* frequency DAC code */
    int32_t code_q;     /* resonance DAC code (higher = less damping) */
    float f_per_code;   /* d(detune)/d(code_f), learned as it goes */
    float q_per_code;   /* d(damp)/d(code_q), negative, learned as it goes */
    int32_t last_code_f, last_code_q;
    float last_detune, last_damp;
    uint8_t have_last_f, have_last_d;
    uint8_t locked;     /* both errors inside one DAC step */
    uint8_t wide;       /* still finding the pitch: use the wide bp thresholds */
    uint8_t creep;      /* steps taken upward on the close thresholds without seeing bp return */
    uint16_t code_min, code_max;
} servo_state_t;

void servo_init(servo_state_t *s, int32_t code_f, int32_t code_q,
                float f_per_code, float q_per_code);
void servo_measure(const servo_setup_t *su, const servo_capture_t *c, servo_result_t *r);
void servo_step(servo_state_t *s, const servo_result_t *r);
/* thresholds to use at a given period, release and level. wide: thresholds
 * far enough out to catch a pair that is several percent slow (less exact);
 * otherwise as close in as the reset pulse allows (the final trim). */
void servo_thresholds(servo_setup_t *su, int wide);

#endif
