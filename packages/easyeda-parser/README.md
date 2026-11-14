# easyeda-parser

Fetch and parse LCSC/EasyEDA component data into structured ComponentData: the filer behind
`parts get` and the part.json models every tool reads. Lives in the parts repo, beside the
data it writes, since 11/13 (before that, in the lcsc2altium repo, which still holds its own copy).

## Filing a part: `file_part` and `lcsc-part` (8/30)

    lcsc-part C7427 -o DIR        DIR/NE556DR/part.json and NE556DR.step

`easyeda_parser.pipeline.file_part` is the one filing pipeline: fetch
(through the response cache), parse, pcbparts.dev enrichment (category,
description, ASCII manufacturer), STEP download, `seat_model_3d`. Both
converters call it; `lcsc2altium --from-json` and `lcsc2diptrace
--from-json` write libraries from its `part.json` without the network.
`Model3D.seated` records that the offset has been rewritten from the
STEP; a writer that sees `seated: false` beside a `step_file_path` is
looking at an unseated model. Every guess the pipeline takes comes back
in `FiledPart.notes`; `lcsc-part` prints them.
