#!/bin/bash
# bash _shared/tools/make_room.sh ROOM [ROOM ...]   final build and pictures, viewer, then the viewer tests: outside, every inside spot, walking and doors
cd "$(dirname "$0")/../.."
for r in "$@"; do
  python3 rooms/$r/scripts/build.py rooms/$r --res-scale ${RES:-100} 2>&1 | grep -E "^ROOM|Error|line [0-9]" | grep -v CUEW
  node _shared/tools/shrink.mjs rooms/$r/$r.glb
  node _shared/viewer/make_viewer.mjs rooms/$r || continue
  { printf 'hero\nwalk\n'; python3 -c "import json;[print(p['label']) for p in json.load(open('rooms/$r/item.json'))['inside']]"; } |
    xargs -d '\n' -P 2 -I{} sh -c 'v="$1"; echo "$v: $(node _shared/viewer/test_viewer.mjs rooms/'$r'/'$r'.html "/tmp/'$r'-$(echo "$v" | tr " " -).png" "$v" < /dev/null)"' _ {}
done
