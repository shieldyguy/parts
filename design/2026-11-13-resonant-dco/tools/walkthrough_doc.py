#!/usr/bin/env python3
"""Builds WALKTHROUGH.md and walkthrough.html in the design folder from one
list of steps, so the two say the same thing. Run it after
evidence/figures.py and evidence/walkthrough.py have made the figures."""
import glob, html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, 'evidence', 'results')

STATUS = [
    ('1', 'Synced sine, THD under 1 % with the sync counted', 'part',
     '0.14–0.21 % on all 128 notes; not met with an LM13700 at its worst-case offset (step 9)'),
    ('2', 'The MCU resets the integrators and sets the level', 'met', 'within 0.03 mV for the sine, 4.9 mV in the hardest case'),
    ('3', 'The MCU controls frequency and resonance', 'met', '8.17 Hz to 21.6 kHz; 1/Q from below zero to 0.71'),
    ('4', 'Eight voices from one microcontroller', 'met', 'eight timers; all eight simulated together, crosstalk −101 dB or lower'),
    ('5', 'Zero aliasing', 'met', 'nothing between the harmonics down to the simulator\'s floor, −116 dB'),
    ('6', 'Pitch within 1 cent on every MIDI note', 'met', 'worst case 0.136 cents'),
]

# (title, [paragraphs], [(figure file, alt text)], rerun command or None)
STEPS = [
    ('The brief\'s example, run as given',
     ['One integrator, reset by a timer to a level a DAC sets. The ramp runs from 0.40 V to 1.535 V and the period is '
      '2.2727 ms whatever the ramp current is: the timer holds the pitch.'],
     [('walk_01_brief_dco.png', 'The brief\'s DCO: a ramp that a timer resets to 0.4 V every 2.27 ms')],
     'ngspice -b example/dco.cir'),
    ('The same idea with two integrators',
     ['A state-variable filter\'s two integrators ring like a pendulum. Reset both once a period and let them turn '
      'exactly once in between, losing nothing, and the reset finds the pair where it would have put it: nothing jumps, '
      'and the output is a pure sine at the timer\'s pitch.',
      'Get either thing wrong and the reset has a correction to make every period. That correction is the distortion: '
      '3.75 % THD with the pair 5 % slow, 4.70 % with a 1/Q of 5 %.'],
     [('walk_02_ideal_pair.png', 'Idealized two-integrator DCO: tuned, 5 % slow, and losing 5 %')],
     'ngspice -b ideal/rdco.cir'),
    ('How wrong may the analog pair be?',
     ['Sweeping the idealized netlist gives the budget every later choice was made against: THD is 0.74 times the '
      'mistuning and 0.94 times the 1/Q left in the ring. For 1 % the pair must be within 1.36 % (23 cents) of the '
      'pitch and within 1.06 % of losing nothing.',
      'A wrong turn worth recording: the pair stands still while the reset pulse holds it, so the obvious thing is to '
      'raise the resonant frequency until a whole turn fits in what is left. That is twenty times worse than leaving it '
      'equal to the pitch (1.5 % against 0.07 % for a pulse 2 % of the period). The turn the pair has not finished is '
      'exactly as long as the wait, so the reset\'s jump makes up for it.'],
     [('walk_03_budget.png', 'THD against mistuning, against loss, and against the reset pulse width')],
     'python3 ideal/budget.py'),
    ('The real circuit',
     ['Each integrator is half an LM13700 charging a 2.2 nF C0G capacitor, with a TLV9064 follower. A third LM13700 '
      'half sets the damping. One 74LVC1G3157 on each capacitor does the reset. The LM13700 needs 9.5 V across it, so '
      'the cell feeds a boost converter and a charge pump: about +6 V and −5.5 V.',
      'The orange box is the exponential converter. It is Chris\'s and has not arrived, so every simulation below runs '
      'on a labelled stand-in: an ideal current that doubles every 0.14 V, with no temperature behaviour.'],
     [('walk_04_schematic.png', 'Schematic of one voice')],
     'python3 bom.py --check    # 308 parts of 43 kinds, all in the library'),
    ('The reset, close up',
     ['Requirement 2. The hardest reset there is: the top note with the pair ringing at 3.3 times the pitch, so the '
      'reset finds both capacitors nearly half a volt from home. They are within 1 mV of where they settle after about '
      '120 ns of the 1 µs pulse.',
      'Two residues show on the millivolt scale. While the switch is closed the integrator is still pushing current '
      'through its 7.8 Ω, which holds bp 4.9 mV off. When the switch opens, charge injection leaves about −3 mV. Both '
      'are the same every period, so they move the level and add no distortion. In the sine the first is 0.03 mV.'],
     [('walk_05_reset.png', 'Both integrator capacitors during one reset pulse')],
     'python3 evidence/req2_reset.py'),
    ('Nothing analog holds the pair on the pitch, so the firmware does',
     ['A free-running pair drifts, and the budget is 1.36 %. So the firmware measures each sounding voice with two of '
      'the STM32\'s comparators and a capture timer, and trims two DAC codes: one for how fast the pair turns, one for '
      'how much it loses.',
      'The test runs the real servo, the C that goes on the chip compiled for the PC, around the SPICE circuit. It '
      'sees only what the capture registers would hold. Started 6 % off with 1.8 % of 1/Q, it is locked in four '
      'steps at 0.16 % THD. The second line is a unit with every part off nominal.',
      'The first version of this measurement took the wave\'s size on trust and was 0.1 % out; real offsets would have '
      'made that several percent. The one that works times one waveform against thresholds a known distance apart.'],
     [('walk_06_servo.png', 'Mistuning, loss and THD at each servo step'),
      ('sine_lock.png', 'The simulated A4 sine at lock, 2 % flat, and with 2 % loss')],
     'python3 evidence/req1_sine.py'),
    ('Every note, and hot and cold',
     ['Requirement 1 on nominal parts. All 128 notes lock, between 0.14 % and 0.21 % THD with every harmonic to the '
      '1023rd counted, so the reset\'s own glitch is in the number. At 0 °C and 50 °C the worst is 0.23 %.'],
     [('thd_notes.png', 'THD at lock for all 128 notes, and at 0 and 50 °C')],
     'python3 evidence/req1_sine.py --all    # and --temps 0,50'),
    ('Real parts\' tolerances',
     ['Twelve units with every resistor, capacitor, offset, switch, comparator, rail and the converter drawn from its '
      'tolerance, three notes each. The servo starts from the nominal codes and has to find each unit\'s tuning. All 36 '
      'lock; the worst is 0.23 %.'],
     [('walk_12_units.png', 'THD at lock for twelve toleranced units')],
     'python3 evidence/tolerance.py'),
    ('Where it breaks: the LM13700\'s input offset',
     ['Found late, and not fixed. An input offset moves the centre a wave swings about by 57 mV for every millivolt, '
      'and the waves have only 0.2 V of room under them. The datasheet allows ±4 mV.',
      'With lp reset to the top of its swing, as first designed, +2 mV on integrator 1 already puts the wave on the '
      'rail. Turning the wave over, so lp is put on the bottom and its free end is where the room is, fixes '
      'integrator 1. Integrator 2 at −4 mV still puts bp on the rail at the full 0.8 V level: 1.55 % THD.',
      'At a 0.65 V level either integrator can be at the limit (0.24 % at worst). With both at the limit together '
      'three of the four corners fail even there. So requirement 1 holds to ±2 mV at full level, five times the '
      'typical offset, and not at the datasheet worst case.'],
     [('walk_10_offsets.png', 'Where lp and bp swing against the rail for each offset and reset level')],
     'python3 evidence/tolerance.py'),
    ('Frequency and resonance under the microcontroller',
     ['Requirement 3. The frequency DAC covers 8.17 Hz to 21.6 kHz at 280 codes an octave, so one code is 4.3 cents: '
      'that is the step the servo trims to. The resonance DAC takes 1/Q from 0.71 down through zero and slightly '
      'beyond, where the ring grows. Set the pair above the pitch and the same voice makes the resonant waves.'],
     [('walk_07_controls.png', 'Resonant frequency and 1/Q against DAC code'),
      ('resonant.png', 'A2 with the pair ringing at 3 and 7.3 times the pitch')],
     'python3 evidence/req3_control.py'),
    ('Eight voices together',
     ['Requirement 4. Eight timers, one per voice, on one STM32G474, using 32 of its 52 pins. All eight voices run in '
      'one simulation with the references, supplies and mixer they share. Each sine is within 0.02 % of what the '
      'voice makes alone, and the other seven sit at −101 dB or lower in any one voice\'s output.'],
     [('walk_08_eight_voices.png', 'Mixer output of eight voices, and each voice\'s THD alone and together')],
     'python3 evidence/req4_voices.py'),
    ('Zero aliasing',
     ['Requirement 5. The sound is never sampled, and every period is a whole number of timer ticks, so the wave '
      'repeats exactly and has harmonics and nothing else. A search between the harmonics finds nothing down to the '
      'simulator\'s own floor. The same search on a control, with the resets timed the way a sampled oscillator times '
      'them, finds its aliases at −37 dB and −23 dB. Below the floor the claim rests on the argument.'],
     [('alias.png', 'Largest line between harmonics: the design and a phase-accumulator control')],
     'python3 evidence/req5_alias.py'),
    ('Pitch',
     ['Requirement 6. The largest rounding error of the whole-number periods is 0.058 cents, at the top note. With the '
      'crystal\'s tolerance, temperature and aging the worst case is 0.136 cents. The simulated output\'s period equals '
      'the timer\'s to 0.00004 cents, whether the analog pair is tuned or 1 % off.'],
     [('walk_09_pitch.png', 'Pitch rounding error for all 128 MIDI notes')],
     'python3 evidence/req6_pitch.py'),
    ('The lowest notes and switch leakage',
     ['An open question for a bench. At the bottom of the keyboard the integrators run on about 90 nA, so a leak out '
      'of an integrator capacitor matters. Every note holds with 10 nA. At the reset switch\'s datasheet limit, 200 nA, '
      'notes 0 to 36 fail. The sheet gives only that test limit; real CMOS switches at room temperature leak picoamps.'],
     [('walk_11_leakage.png', 'THD at lock against reset-switch leakage for the five lowest octave notes')],
     'python3 evidence/leakage.py'),
]

AUDIO = [
    ('1_sine_A4.wav', 'One voice, A4, the plain sine'),
    ('2_notes_and_levels.wav', 'Ten notes over five octaves, each shaped with the reset level alone: there is no VCA'),
    ('3_resonant_sweep.wav', 'A2 with the pair ringing from the pitch up to 24 times it and back'),
    ('4_resonance_amount.wav', 'A2 ringing at 7.3 times the pitch while 1/Q goes from 0.5 to 0.01 and back'),
    ('5_eight_voices.wav', 'Eight voices coming in one at a time'),
    ('6a_glide_timer.wav', 'A bright resonant wave gliding from 1 kHz to 6.6 kHz, resets from the voice timer'),
    ('6b_glide_aliased_control.wav', 'A control, not the design: the same glide with resets from a 48 kHz phase accumulator. The tones that move against the glide are aliases'),
]

NOT_SHOWN = [
    'The exponential converter: everything ran on the stand-in, which has no temperature drift.',
    'Anything on a bench. Nothing was built.',
    'Noise. Not simulated; the servo was tested with noiseless comparators.',
    'Requirement 1 at the LM13700\'s worst-case offset (step 9).',
    'The boost converter: datasheet arithmetic only, the library has no model of it.',
    'The firmware on a chip: it compiles without warnings and has never run.',
    'Aliasing below the simulator\'s floor: there the claim rests on the argument, not the measurement.',
]

INTRO = ('An eight-voice sound source built on a state-variable filter\'s two integrators. A timer resets both once a '
         'period; between resets they ring. This is the work in the order it was done, one picture a step. Nothing was '
         'built: every figure is from ngspice on the netlists in this folder, and each step names the command that '
         'reproduces it.')
STANDIN = ('The exponential converter is Chris\'s and has not arrived. Every result that involves the frequency control '
           'was got with a labelled stand-in.')


def checks():
    out = []
    for f in sorted(glob.glob(os.path.join(R, '*.txt'))):
        for line in open(f):
            line = line.rstrip()
            if re.match(r'(PASS|FAIL|NOT MET)\b', line):
                out.append('%-26s %s' % (os.path.basename(f), line))
    return out


def markdown():
    m = ['# The work, step by step', '', INTRO, '', '**' + STANDIN + '**', '',
         'The full account, the file list and what could not be shown are in [README.md](README.md). '
         'The same walkthrough as a page, with the sound files playable: `walkthrough.html`. '
         'Figures: `python3 evidence/figures.py && python3 evidence/walkthrough.py`.', '',
         '| | requirement | | |', '| --- | --- | --- | --- |']
    word = dict(met='met', part='**met in part**')
    for n, req, st, note in STATUS:
        m.append('| %s | %s | %s | %s |' % (n, req, word[st], note))
    for i, (title, paras, figs, cmd) in enumerate(STEPS, 1):
        m += ['', '## %d. %s' % (i, title), '']
        for p in paras:
            m += [p, '']
        for f, alt in figs:
            m += ['![%s](figures/%s)' % (alt, f), '']
        if cmd:
            m += ['    ' + cmd]
    m += ['', '## %d. Listen' % (len(STEPS) + 1), '',
          'lp out of the transistor-level simulation, recorded the way a sound card would: 20 kHz low-pass, 48 kHz, 24 bit.', '']
    for f, what in AUDIO:
        m.append('- [`audio/%s`](audio/%s): %s' % (f, f, what))
    m += ['', '    python3 audio/render.py', '', '## Not shown', '']
    m += ['- ' + s for s in NOT_SHOWN]
    m += ['', 'The complete list is in the README.', '', '## Every check, as the reports print it', '', '```']
    m += checks()
    m += ['```', '']
    return '\n'.join(m)


CSS = """
/* layout: one reading column of numbered steps; text held to a measure, figures on plates the full column width */
:root {
  --bg: #f6f7f9; --panel: #ffffff; --fg: #14181d; --muted: #5b6470; --rule: #d9dee5;
  --accent: #2a78d6; --ok: #0b7a3b; --warn: #b4530a; --plate: #fcfcfb; --code-bg: #eceff3;
  --display: "Space Grotesk", "Segoe UI", system-ui, sans-serif;
  --body: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #111418; --panel: #191d23; --fg: #e8ebef; --muted: #9aa4b1; --rule: #2c333c;
  --accent: #5b9cec; --ok: #4cc27f; --warn: #f0a253; --plate: #fcfcfb; --code-bg: #20262e; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #111418; --panel: #191d23; --fg: #e8ebef; --muted: #9aa4b1; --rule: #2c333c;
  --accent: #5b9cec; --ok: #4cc27f; --warn: #f0a253; --plate: #fcfcfb; --code-bg: #20262e; color-scheme: dark }
body { background: var(--bg); color: var(--fg); font-family: var(--body); font-size: 16px; line-height: 1.6;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
  padding-block: 40px 72px; }
.page { max-width: 1040px; margin: 0 auto; display: flex; flex-direction: column; gap: 56px; }
header { display: flex; flex-direction: column; gap: 16px; }
.eyebrow { font-family: var(--mono); font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
h1 { font-family: var(--display); font-weight: 600; font-size: clamp(30px, 5vw, 46px); line-height: 1.08; margin: 0; text-wrap: balance; }
h2 { font-family: var(--display); font-weight: 600; font-size: clamp(21px, 3vw, 27px); line-height: 1.2; margin: 0; text-wrap: balance; }
p { margin: 0; max-width: 68ch; }
.lede { font-size: 18px; color: var(--fg); }
.standin { border: 1px solid var(--rule); padding: 12px 14px; background: var(--panel); max-width: 68ch; }
.standin .tag { display: block; font-family: var(--mono); font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--warn); }
.status { width: 100%; border-collapse: collapse; font-size: 15px; }
.status td { text-align: left; vertical-align: top; padding: 9px 10px 9px 0; }
.status tr { border-top: 1px solid var(--rule); }
.status tr:last-child { border-bottom: 1px solid var(--rule); }
.status .n { font-family: var(--mono); color: var(--muted); width: 2ch; }
.status .note { color: var(--muted); }
.tablewrap { overflow-x: auto; }
.pill { display: inline-block; white-space: nowrap; font-family: var(--mono); font-size: 12px; padding: 2px 8px; border-radius: 999px; border: 1px solid currentColor; }
.pill.met { color: var(--ok); } .pill.part { color: var(--warn); }
.step { display: grid; grid-template-columns: 3.2rem minmax(0, 1fr); column-gap: 8px; }
.step .num { font-family: var(--mono); font-size: 14px; color: var(--muted); padding-top: 7px; font-variant-numeric: tabular-nums; }
.step .body { display: flex; flex-direction: column; gap: 14px; min-width: 0; }
figure { margin: 6px 0 0; background: var(--plate); border: 1px solid var(--rule); border-radius: 6px; padding: 10px; overflow-x: auto; }
figure img { display: block; width: 100%; height: auto; min-width: 560px; }
.cmd { font-family: var(--mono); font-size: 13px; background: var(--code-bg); color: var(--fg); padding: 8px 12px; border-radius: 4px; overflow-x: auto; white-space: pre; }
.cmd::before { content: "rerun  "; color: var(--muted); }
.tracks { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px; }
.tracks li { display: grid; grid-template-columns: minmax(0, 1fr) minmax(220px, 320px); gap: 6px 20px; align-items: center; padding-top: 14px; border-top: 1px solid var(--rule); }
.tracks .name { font-family: var(--mono); font-size: 13px; color: var(--muted); display: block; }
audio { width: 100%; height: 36px; }
ul.plain { margin: 0; padding-left: 1.2em; max-width: 68ch; display: flex; flex-direction: column; gap: 6px; }
details { border-top: 1px solid var(--rule); padding-top: 12px; }
summary { cursor: pointer; font-family: var(--display); font-weight: 600; font-size: 17px; }
summary:focus-visible, audio:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
pre.log { font-family: var(--mono); font-size: 12px; line-height: 1.5; background: var(--code-bg); padding: 12px; border-radius: 4px; overflow-x: auto; margin: 12px 0 0; }
footer { color: var(--muted); font-size: 14px; }
@media (max-width: 640px) {
  .step { grid-template-columns: minmax(0, 1fr); } .step .num { padding-top: 0; }
  .tracks li { grid-template-columns: minmax(0, 1fr); }
  .status tr { display: grid; grid-template-columns: 2.4ch minmax(0, 1fr) auto; }
  .status td.note { grid-column: 2 / -1; padding-top: 0; }
}
"""


def page():
    e = html.escape
    h = ['<title>Resonant DCO Walkthrough</title>',
         '<meta name="claude:viewport-fit-sides" content="cover">',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;600&family=Space+Grotesk:wght@500;600&display=swap">',
         '<style>' + CSS + '</style>',
         '<div class="page">',
         '<header>',
         '<div class="eyebrow">Eight-voice resonant DCO · simulation only · ngspice 42</div>',
         '<h1>The work, step by step</h1>',
         '<p class="lede">%s</p>' % e(INTRO),
         '<p class="standin"><span class="tag">Missing</span>%s</p>' % e(STANDIN),
         '<div class="tablewrap"><table class="status"><tbody>']
    word = dict(met='met', part='met in part')
    for n, req, st, note in STATUS:
        h.append('<tr><td class="n">%s</td><td>%s</td><td><span class="pill %s">%s</span></td><td class="note">%s</td></tr>'
                 % (n, e(req), st, word[st], e(note)))
    h += ['</tbody></table></div>', '</header>']
    for i, (title, paras, figs, cmd) in enumerate(STEPS, 1):
        h += ['<section class="step" id="step-%d">' % i, '<div class="num">%02d</div>' % i, '<div class="body">',
              '<h2>%s</h2>' % e(title)]
        h += ['<p>%s</p>' % e(p) for p in paras]
        for f, alt in figs:
            h.append('<figure><img src="figures/%s" alt="%s" loading="lazy"></figure>' % (f, e(alt)))
        if cmd:
            h.append('<div class="cmd">%s</div>' % e(cmd))
        h += ['</div>', '</section>']
    n = len(STEPS) + 1
    h += ['<section class="step" id="step-%d">' % n, '<div class="num">%02d</div>' % n, '<div class="body">',
          '<h2>Listen</h2>',
          '<p>lp out of the transistor-level simulation, recorded the way a sound card would: 20 kHz low-pass, 48 kHz, '
          '24 bit. The last two are a pair: 6a is the design, 6b is a deliberate aliased control.</p>',
          '<ul class="tracks">']
    for k, (f, what) in enumerate(AUDIO):
        h.append('<li><div><span class="name">%s</span>%s</div><audio id="track-%d" controls preload="none" src="audio/%s"></audio></li>'
                 % (e(f), e(what), k, f))
    h += ['</ul>', '<div class="cmd">python3 audio/render.py</div>', '</div>', '</section>',
          '<section class="step"><div class="num"></div><div class="body">',
          '<h2>Not shown</h2>', '<ul class="plain">']
    h += ['<li>%s</li>' % e(s) for s in NOT_SHOWN]
    h += ['</ul>', '<p>The complete list is in the README beside the netlists.</p>',
          '<details><summary>Every check, as the reports print it</summary>',
          '<pre class="log">%s</pre>' % e('\n'.join(checks())), '</details>',
          '</div></section>',
          '<footer>Figures: python3 evidence/figures.py &amp;&amp; python3 evidence/walkthrough.py. '
          'Everything: sh run_all.sh, an hour and three quarters on four cores.</footer>',
          '</div>']
    return '\n'.join(h) + '\n'


open(os.path.join(ROOT, 'WALKTHROUGH.md'), 'w').write(markdown())
open(os.path.join(ROOT, 'walkthrough.html'), 'w').write(page())
print('steps', len(STEPS), 'checks', len(checks()))
