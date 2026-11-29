#!/bin/bash
# usage: tools/p4publish.sh "commit msg" lab35 [lab33 ...]   (made by Claude) — cache-bust, bump sw, offline list, push, wait for Pages
set -e; cd "$(dirname "$0")/.."; MSG=$1; shift; TS=$(date +%s)
for L in "$@"; do sed -i -E "s/(${L}\.html)\?v=[0-9]+/\1?v=$TS/g" p4-study-photos/index.html gross-anatomy-practical4.html; done
python3 - "$TS" <<'P'
import re,sys
sw=open('sw.js').read(); m=re.search(r"ksu-study-mate-v(\d+)-\d+",sw); open('sw.js','w').write(sw.replace(m.group(0),f"ksu-study-mate-v{int(m.group(1))+1}-{sys.argv[1]}"))
P
python3 tools/p4offline.py >/dev/null
git add -A p4-study-photos tools sw.js p4-offline.json gross-anatomy-practical4.html
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01WniGz57r7ga5VRsHeMNqsR"
git fetch -q origin main && git rebase -q origin/main && git push -q origin HEAD:main
H=$(git rev-parse --short=7 HEAD)
for i in $(seq 1 30); do r=$(gh api "repos/bzering-VETMED/KSU-Vet-School-Study-Mate/actions/runs?per_page=1" --jq '.workflow_runs[0]|.head_sha[0:7]+" "+.status+" "+(.conclusion//"")'); case "$r" in $H*completed*) echo "$r"; exit 0;; esac; timeout 15 tail -f /dev/null || true; done
