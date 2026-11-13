#!/bin/bash
# Screenshots of every sheet into doc/ (needs kicad-cli, node and playwright).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
GS_LIB="$(cd ../../kicad && pwd)" kicad-cli sch export svg -o "$T" voice-backend.kicad_sch >/dev/null
cat > "$T/shot.js" <<'JS'
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [svg, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2200, height: 600 }, deviceScaleFactor: 1 });
  const d = 'data:image/svg+xml;base64,' + fs.readFileSync(svg).toString('base64');
  await p.setContent(`<body style="margin:0;background:white"><img src="${d}" style="width:100%"></body>`); await p.waitForTimeout(600);
  await p.screenshot({ path: out, fullPage: true }); await b.close();
})();
JS
n=1
for s in "voice-backend" "voice-backend-Power" "voice-backend-Bias" "voice-backend-Cutoff CV" "voice-backend-SVF" "voice-backend-VCA"; do
  name=$(echo "$s" | sed 's/voice-backend-//; s/voice-backend/top/; s/ /_/g' | tr A-Z a-z)
  node "$T/shot.js" "$T/$s.svg" "doc/sheet_${n}_${name}.png"; n=$((n+1))
done
rm -rf "$T"
