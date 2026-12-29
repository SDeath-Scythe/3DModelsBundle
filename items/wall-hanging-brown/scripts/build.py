"""Woven panel in brown and sand, in a dark brown wood frame, hung on its corner."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hanging import hanging
hanging("wall-hanging-brown", "weave_brown.jpg", "#38251b")
