"""Run the GUI tests without a display."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
