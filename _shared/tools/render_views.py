"""Take pictures again from an item's saved .blend, without building it again.
python3 _shared/tools/render_views.py ITEM_DIR [--samples N --res-scale P --views 01,04]"""
import os, sys, bpy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import hotelkit as hk
a = hk.args()
key = os.path.basename(os.path.abspath(a.out))
bpy.ops.wm.open_mainfile(filepath=os.path.join(a.out, key + ".blend"))
hk.render(a)
