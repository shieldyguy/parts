#!/bin/sh
# review.sh sch DESIGN | pcb BOARD [copper] — the sch MCP's sch_review / pcb_review from a shell, for a machine with no MCP client
# It is the same code the MCP server runs (tools/sch/sch/mcp_server.py --call): the drafter or the
# layout agent as its own `claude -p`, its answer filed by the tool. Prints the text parts.
set -e
. /opt/gs/env.sh
out=$(mktemp)
case "$1" in
  sch) printf '{"design": "%s"}' "$(readlink -f "$2")" | /opt/gs/venv/bin/python -m sch.mcp_server --call sch_review "$out" ;;
  pcb) if [ "$3" = copper ]; then c=true; else c=false; fi
       printf '{"board": "%s", "copper": %s}' "$(readlink -f "$2")" "$c" | /opt/gs/venv/bin/python -m sch.mcp_server --call pcb_review "$out" ;;
  *) echo "usage: review.sh sch DESIGN | pcb BOARD [copper]" >&2; exit 2 ;;
esac
python3 -c "
import json,sys
for k,p in json.load(open('$out')):
    print(p if k=='text' else '[image]')
"
rm -f "$out"
