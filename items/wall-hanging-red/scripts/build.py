"""Woven panel in red and cream, in a dark red wood frame, hung on its corner."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hanging import hanging
hanging("wall-hanging-red", "weave_red.jpg", "#5a1f1c")
