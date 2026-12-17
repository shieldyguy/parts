# parts

Chris McDowell's parts library: every part filed for his designs, complete.
Plain git, everything committed, so one clone is the whole library, offline.

    parts/<MPN>/       part.json (JLC/EasyEDA record), pins.md (the electrical
                       envelope), datasheet.pdf, model/<MPN>.step, symbol/ and
                       footprint/ previews. The part folder is the source.
    packages/          easyeda-parser: the filer (`lcsc-part`, which `parts get` runs, 11/13);
                       the part.json models it files with are tools' (lcsc2kicad.part, 11/14)
    kicad/             the KiCad library built from the parts:
      GS.kicad_sym     symbols
      GS.pretty/       footprints
      GS.3dshapes/     STEP models, a plain copy of each part's model, by name

KiCad finds it through the GS_LIB path variable, set to <this repo>/kicad.
The tools (github.com/shieldyguy/tools: `parts`, `sch`, `pcb`) read and write
it; `parts get <LCSC>` files a new part. See parts/README.md for the formats.

kicad/GS.kicad_sym is one file that every filing adds to at its end. A merge
that conflicts in it is settled by `parts library merge --write`, by whole
symbol, and `parts library check --symbols` reads it whole: every symbol, none
twice, each filed part with its symbol.

This is the house library, the one real designs use. A second set, the cloud
libraries, exists for evaluation tasks and shares no files with this one:
`~/tools/docs/parts-libraries.md` is the guide to both. Nothing from there is
filed here, and nothing from here goes there.

Model file names are load-bearing: boards name models by file
(${GS_LIB}/GS.3dshapes/<MPN>.step). Never rename or merge them.
