#!/bin/bash
# bash _shared/tools/make_item.sh ITEM [ITEM ...]   final build, checks, viewer and viewer test, one item after another
cd "$(dirname "$0")/../.."
for i in "$@"; do
  python3 items/$i/scripts/build.py items/$i --res-scale ${RES:-60} 2>&1 | grep -E "^ITEM|Error|line [0-9]" | grep -v CUEW
  python3 _shared/tools/check_item.py items/$i 2>&1 | grep -E "^note|^PROBLEM|^PASS|^FAIL|Error"
  node _shared/viewer/make_viewer.mjs items/$i && node _shared/viewer/test_viewer.mjs items/$i/$i.html /tmp/$i.png
done
