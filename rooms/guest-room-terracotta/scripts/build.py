"""Hotel double room with its bathroom, in terracotta. Everything is in _shared/guestroom.py, which makes the same room in each color set.
Run from the repo root: python3 rooms/guest-room-terracotta/scripts/build.py rooms/guest-room-terracotta"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from guestroom import *

guest_room(args(), "guest-room-terracotta", "terracotta", "art-dunes")
