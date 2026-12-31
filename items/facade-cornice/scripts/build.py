"""A white cornice for the top of an outside wall, 2.4 m long, on a row of small brackets. The back is on y = 0 and the foot on z = 0. Sections sit side by side without a break."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-cornice")
L, N = 2.40, 6
prism("board", [(.01, .010), (-.035, .010), (-.035, .350), (.01, .350)], -L / 2, L / 2, root, taupe(), plane="yz", uv=1.2)
prism("foot", [(.01, -.07), (-.07, -.07), (-.09, -.04), (-.09, .01), (.01, .01)], -L / 2, L / 2, root, white(), plane="yz", uv=1.2)
prism("top", [(.01, .35), (-.42, .35), (-.42, .358), (-.44, .358), (-.44, .35), (-.46, .37), (-.46, .44), (-.52, .50), (-.52, .56), (.01, .60)], -L / 2, L / 2, root, white(), plane="yz", uv=1.2)
for i in range(N):
    x = -L / 2 + L / N * (i + .5)
    prism(f"bracket_{i+1}", [(-.03, .05), (-.075, .055), (-.10, .085), (-.115, .13), (-.14, .18), (-.19, .22), (-.27, .245), (-.34, .265), (-.375, .30), (-.38, .353), (-.03, .353)], x - .055, x + .055, root, white(), plane="yz", uv=1.2)

finish(a, {
    "02_closeup_brackets": dict(direction=(-.7, -1, -.4), box=((-1.2, -.5, -.05), (-.3, 0, .6)), lens=65),
    "03_from_above": dict(direction=(-.4, -1, .7), lens=60),
}, hero=(-.7, -1, -.25), lift=4)
