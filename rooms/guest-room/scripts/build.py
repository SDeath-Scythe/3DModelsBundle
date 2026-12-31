"""Hotel double room with its bathroom, in green. Everything is in _shared/guestroom.py, which makes the same room in each color set.
Run from the repo root: python3 rooms/guest-room/scripts/build.py rooms/guest-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from guestroom import *

guest_room(args(), "guest-room", "olive", "art-star-panel")
