"""Washing machine with a round glass door, a soap drawer and a steel drum."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from appliance import *
a = args()
root = start("washing-machine")
machine(root, dryer=False)
if os.environ.get("OPEN"): bpy.data.objects["door"].rotation_euler.z = math.radians(-110)
finish(a, {
    "02_closeup_panel": dict(direction=(.2, -1, .3), box=((-.30, -.31, .70), (.30, -.28, .85)), lens=70),
    "03_closeup_door": dict(direction=(-.5, -1, .25), box=((-.24, -.33, .20), (.24, -.28, .66)), lens=65),
}, hero=(-.55, -1, .35))
