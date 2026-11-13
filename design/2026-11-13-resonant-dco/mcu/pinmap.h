/* Written by pins.py from the checked pin map. Do not edit. */
#ifndef PINMAP_H
#define PINMAP_H
/* port index 0=A 1=B 2=C 5=F, pin number, alternate function (0xFF: analog, 0xFE: GPIO out) */
typedef struct { unsigned char port, pin, af; } pin_t;
#define PIN_RESET1     ((pin_t){2,  0, 0x02})  /* PC0, LQFP64 pin 8: TIM1_CH1 */
#define PIN_RESET2     ((pin_t){2,  6, 0x02})  /* PC6, LQFP64 pin 38: TIM3_CH1 */
#define PIN_RESET3     ((pin_t){1,  6, 0x02})  /* PB6, LQFP64 pin 59: TIM4_CH1 */
#define PIN_RESET4     ((pin_t){1,  2, 0x02})  /* PB2, LQFP64 pin 26: TIM5_CH1 */
#define PIN_RESET5     ((pin_t){0, 15, 0x02})  /* PA15, LQFP64 pin 51: TIM8_CH1 */
#define PIN_RESET6     ((pin_t){1, 14, 0x01})  /* PB14, LQFP64 pin 36: TIM15_CH1 */
#define PIN_RESET7     ((pin_t){1,  4, 0x01})  /* PB4, LQFP64 pin 57: TIM16_CH1 */
#define PIN_RESET8     ((pin_t){1,  9, 0x01})  /* PB9, LQFP64 pin 62: TIM17_CH1 */
#define PIN_CV_FREQ    ((pin_t){0,  4, 0xFF})  /* PA4, LQFP64 pin 18: DAC1_OUT1 */
#define PIN_CV_RES     ((pin_t){0,  5, 0xFF})  /* PA5, LQFP64 pin 19: DAC1_OUT2 */
#define PIN_CV_LEVEL   ((pin_t){0,  6, 0xFF})  /* PA6, LQFP64 pin 20: DAC2_OUT1 */
#define PIN_LEVEL2     ((pin_t){1, 12, 0xFF})  /* PB12, LQFP64 pin 34: OPAMP4_VOUT */
#define PIN_CV_STROBE  ((pin_t){2,  2, 0x06})  /* PC2, LQFP64 pin 10: TIM20_CH2 */
#define PIN_CV_A0      ((pin_t){2, 10, 0xFE})  /* PC10, LQFP64 pin 52: GPIO */
#define PIN_CV_A1      ((pin_t){2, 11, 0xFE})  /* PC11, LQFP64 pin 53: GPIO */
#define PIN_CV_A2      ((pin_t){2, 12, 0xFE})  /* PC12, LQFP64 pin 54: GPIO */
#define PIN_MEAS_LP    ((pin_t){0,  1, 0xFF})  /* PA1, LQFP64 pin 13: COMP1_INP */
#define PIN_MEAS_BP    ((pin_t){0,  7, 0xFF})  /* PA7, LQFP64 pin 21: COMP2_INP */
#define PIN_MEAS_RST   ((pin_t){0,  0, 0x0E})  /* PA0, LQFP64 pin 12: TIM2_ETR */
#define PIN_MEAS_A0    ((pin_t){1, 10, 0xFE})  /* PB10, LQFP64 pin 30: GPIO */
#define PIN_MEAS_A1    ((pin_t){1, 13, 0xFE})  /* PB13, LQFP64 pin 35: GPIO */
#define PIN_MEAS_A2    ((pin_t){1, 15, 0xFE})  /* PB15, LQFP64 pin 37: GPIO */
#define PIN_MIDI_RX    ((pin_t){1,  7, 0x07})  /* PB7, LQFP64 pin 60: USART1_RX */
#define PIN_BOOST_EN   ((pin_t){2, 13, 0xFE})  /* PC13, LQFP64 pin 2: GPIO */
#define PIN_MUTE       ((pin_t){2,  4, 0xFE})  /* PC4, LQFP64 pin 22: GPIO */
#define PIN_VBAT_SENSE ((pin_t){2,  5, 0xFF})  /* PC5, LQFP64 pin 23: ADC2_IN11 */
#endif
