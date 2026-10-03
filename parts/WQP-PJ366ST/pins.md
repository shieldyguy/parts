# WQP-PJ366ST — Thonkiconn stereo 3.5 mm TRS jack, vertical, PCB pins, M6 bushing

- datasheet: datasheet.pdf — QingPu's product-page drawing (three images: front,
  side, schematic and PCB layout), fetched 10/3 from
  http://www.qingpu-electronics.com/en/products/WQP-PJ366ST-364.html. QingPu now
  sells it as WQP-WQP419GR; PJ366ST is the earlier name for the same jack.
- pins, from the drawing's schematic and PCB LAYOUT (top view): 1 = sleeve, the bent
  pin at the body's foot; 2 = ring; 3 = tip. No switch: three pins, nothing
  normalled. The schematic draws pin 3 with the same hook the mono WQP518MA's
  drawing gives its tip. Pad 1 to 2 is 3.1 mm, 2 to 3 is 8.3 mm, all on one line;
  the bushing's centre is 6.48 mm from pin 1. Same pin line as the mono.
- footprint: KiCad MR !4401's WQP419GR (KiCad's PJ398SM with its outline widened to
  10 mm), pads renamed 1/2/3 to the drawing; holes 1.22 mm (1), 1.42 (2), 1.43 (3).
  The drawing's blades are 0.6 x 1.3, 0.6 x 1.5, 0.5 x 1.5 mm. KiCad's own library
  has no PJ366ST footprint (10/3, release, nightly and GitLab master).
- body shared with the mono WQP518MA; the stereo moves only internals (Chris, 10/3). 9 mm body
  over the board; bushing 5.5 mm, M6 threaded 4.5 mm; the panel seats 10 mm up, level with an
  RK09 pot's (Chris, 10/3), and takes a 6 mm hole. QingPu's drawing gives its outline 10 mm wide (the mono's says
  9); the footprint keeps 10.
- 3D: Chris's PJ301M-12 Thonkiconn v0.2 SIMPLE, no threads; seated by hand from its pins.
- ratings: none on QingPu's page.
- stock: Thonk, Exploding Shed, Danesi; not at JLC or LCSC.
- footprint origin: the bore's centre (10/3, `parts origin`), from the PCB LAYOUT (top view, image 3): on the pin line, 6.48 mm from pin 1, 3.38 from pin 2, 4.92 from pin 3; pads at y -6.48, -3.38, +4.92 mm. The STEP's offset moved with it (-7.23 to -0.75 mm, its own bore at -0.75).
