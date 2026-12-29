# src/maxson_build_utils/gui_multiplex.py
from __future__ import annotations

import logging

# import sys
from enum import Enum

# from pathlib import Path

# import pyhabitat
# from rich.console import Console

logger = logging.getLogger(__name__)


class GuiInterface(str, Enum):
    NONE = "none"
    TK = "tkinter"
    KIVY = "kivy"
    WEBVIEW = "webview"
