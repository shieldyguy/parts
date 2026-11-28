/* servo.c -- see servo.h. */
#include <math.h>
#include "servo.h"

#define PI_F 3.14159265358979f

void servo_init(servo_state_t *s, int32_t code_f, int32_t code_q,
                float f_per_code, float q_per_code)
{
    s->code_f = code_f;
    s->code_q = code_q;
    s->f_per_code = f_per_code;
    s->q_per_code = q_per_code;
    s->have_last_f = s->have_last_d = 0;
    s->locked = 0;
    s->wide = 1;
    s->creep = 0;
    s->code_min = 400;      /* the buffered DAC reaches 0.2 V .. VREF+ - 0.2 V */
    s->code_max = 3695;
}

/* Choose the bp thresholds. bp's last crossing must come before the next reset
 * even when the pair is slow, so d1 has to be worth more of the turn than the
 * reset pulse takes.
 *   close in: 0.6 % of a turn more than the pulse, never under 0.8 %; d2 twice
 *             d1. As little of the turn as possible is extrapolated.
 *   wide:     6 % of a turn, d2 one and a half times d1. Catches a pair up to
 *             5 % slow, well enough to bring it inside the close thresholds. */
void servo_thresholds(servo_setup_t *su, int wide)
{
    float frac = (float)su->release / (float)su->period + 0.006f;
    if (frac < 0.008f) frac = 0.008f;
    if (frac > 0.035f) frac = 0.035f;
    if (wide) frac = 0.06f;
    su->d1 = su->level * sinf(2.0f * PI_F * frac);
    su->d2 = (wide ? 1.5f : 2.0f) * su->d1;
    su->d_lp = su->level * 0.031f;          /* a quarter radian either side of the peak */
}

/* The pair is let go at `release` from the point (level, bp level) and turns
 * through an angle w*(t - release). A whole turn is 2*pi. Seen from the centre
 * of the turn, bp = -R*sin(angle + phi): it goes down first, comes back up
 * through its start value half a turn later, and comes down to it again as
 * the turn closes. */
void servo_measure(const servo_setup_t *su, const servo_capture_t *c, servo_result_t *r)
{
    const float n = (float)su->period;
    const float t0 = (float)su->release;
    const uint32_t half = su->period / 2u;
    float w = 2.0f * PI_F / n;              /* rad per tick, if nothing better */
    float x1, x2, a1, a2, kappa, per_volt, turn, th1, th2, ca, cb, den, mid;

    r->detune = 0.0f; r->damp = 0.0f; r->phi = 0.0f;
    r->have_f = r->have_d = r->slow = r->lossy = 0;

    if (c->hi1_fall > half && c->hi2_fall > half && c->hi1_fall > c->hi2_fall
        && c->lo1_fall > 0u && c->lo2_fall > c->lo1_fall && c->lo2_fall < half) {
        /* ticks bp takes per volt near its start value, both sides averaged */
        per_volt = 0.5f * (((float)c->hi1_fall - (float)c->hi2_fall)
                           + ((float)c->lo2_fall - (float)c->lo1_fall)) / (su->d2 - su->d1);
        /* bp is a sine there, not a line: the first d1 goes a shade quicker
         * than the stretch from d1 to d2 that was timed. `level` only sets
         * the size of this small correction. */
        x1 = su->d1 / su->level;
        x2 = su->d2 / su->level;
        if (x2 > 0.95f) x2 = 0.95f;
        a1 = asinf(x1);
        a2 = asinf(x2);
        kappa = (a1 / x1) * (x2 - x1) / (a2 - a1);
        turn = ((float)c->hi1_fall - (float)c->lo1_fall) + 2.0f * su->d1 * per_volt * kappa;
        w = 2.0f * PI_F / turn;
        r->detune = n / turn - 1.0f;
        r->have_f = 1;
        if (c->hi1_rise > 0u && c->lo1_rise > 0u) {
            /* the four d1 crossing angles add up to 4*pi - 4*phi exactly */
            mid = 0.25f * ((float)c->hi1_rise + (float)c->lo1_rise
                           + (float)c->hi1_fall + (float)c->lo1_fall) - t0;
            r->phi = PI_F - w * mid;
        }
    } else if (c->hi1_rise > 0u && c->lo1_rise > 0u) {
        /* bp never came back down before the reset: the turn is too short to
         * time. The half-turn crossings still give a rough rate. */
        mid = 0.5f * ((float)c->hi1_rise + (float)c->lo1_rise) - t0;
        w = PI_F / mid;
        r->detune = w * n / (2.0f * PI_F) - 1.0f;
        r->slow = 1;
    } else {
        r->slow = 1;
        r->detune = -0.5f;
    }

    /* damping, from lp either side of its peak */
    if (r->have_f && c->lp_fall > 0u && c->lp_fall < half) {
        if (c->lp_rise > half) {
            /* lp = R*cos(angle + phi)*exp(-damp*angle/2) about its centre. It
             * crosses the same threshold th1 after the start and th2 before
             * the close; equating the two and keeping first order in damp: */
            th1 = w * ((float)c->lp_fall - t0);
            th2 = 2.0f * PI_F - w * ((float)c->lp_rise - t0);
            ca = cosf(th1 + r->phi);
            cb = cosf(r->phi - th2);
            den = PI_F * cb - 0.5f * (th2 * cb + th1 * ca);
            r->damp = (cb - ca) / den;
            r->have_d = 1;
        } else {
            r->lossy = 1;           /* lost more than d_lp over the turn */
        }
    }
}

static int32_t clampi(int32_t v, int32_t lo, int32_t hi)
{
    return v < lo ? lo : (v > hi ? hi : v);
}

static int32_t roundi(float v)
{
    return (int32_t)(v >= 0.0f ? v + 0.5f : v - 0.5f);
}

/* One correction. Each loop is a plain integrator with the plant's slope
 * learned from its own last move (a secant), so a converter whose volts per
 * octave are not what was assumed still converges. */
void servo_step(servo_state_t *s, const servo_result_t *r)
{
    int32_t df = 0, dq = 0;
    float slope;
    const uint8_t was_wide = s->wide;

    if (r->slow && !r->have_f) {
        /* bp never came back before the reset: the pair is slower than the
         * thresholds reach. */
        s->have_last_f = 0;
        if (was_wide) {
            /* The half-turn estimate is only good to a few percent (the tilt
             * of the start point is in it), so it is trusted when it says
             * "far", and otherwise the frequency goes up 3 %. */
            float e = r->detune;
            if (e < -0.5f) e = -0.5f;
            df = roundi(0.03f / s->f_per_code);
            if (e < -0.10f) df = roundi(-e / s->f_per_code);
        } else {
            /* On the close thresholds, just handed over from the wide ones,
             * whose answer can be a couple of percent out when the wave sits
             * well off centre. Creep up 1 % at a time until bp shows. */
            df = roundi(0.01f / s->f_per_code);
            if (++s->creep > 8) {
                s->creep = 0;
                s->wide = 1;
            }
        }
    } else if (r->have_f) {
        if (s->have_last_f && s->code_f != s->last_code_f) {
            slope = (r->detune - s->last_detune) / (float)(s->code_f - s->last_code_f);
            if (slope > 0.3f * s->f_per_code && slope < 3.0f * s->f_per_code)
                s->f_per_code = slope;
        }
        s->last_code_f = s->code_f;
        s->last_detune = r->detune;
        s->have_last_f = 1;
        s->creep = 0;
        df = roundi(-r->detune / s->f_per_code);
        /* inside half a percent on the wide thresholds: go to the close ones */
        if (was_wide && r->detune > -0.005f && r->detune < 0.005f) {
            s->wide = 0;
            s->have_last_f = 0;
        }
    }

    if (r->lossy) {
        dq = 28;                    /* lp fell short by more than d_lp, about 1 % of 1/Q:
                                       take that much damping off and look again */
        s->have_last_d = 0;
    } else if (r->have_d) {
        if (s->have_last_d && s->code_q != s->last_code_q) {
            slope = (r->damp - s->last_damp) / (float)(s->code_q - s->last_code_q);
            if (slope < 0.3f * s->q_per_code && slope > 3.0f * s->q_per_code)
                s->q_per_code = slope;
        }
        s->last_code_q = s->code_q;
        s->last_damp = r->damp;
        s->have_last_d = 1;
        dq = roundi(-r->damp / s->q_per_code);
    }

    /* locked only on a measurement made with the close thresholds */
    s->locked = (!was_wide && r->have_f && r->have_d && df == 0 && dq == 0);
    s->code_f = clampi(s->code_f + df, s->code_min, s->code_max);
    s->code_q = clampi(s->code_q + dq, s->code_min, s->code_max);
}
