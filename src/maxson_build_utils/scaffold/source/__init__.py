# src/maxson_build_utils/scaffold/source/__init__.py
from __future__ import annotations

# --- source code ---
from ._init import run_init_init
from ._main import run_init_main
from ._version import run_init_version, run_init_version_num
from .buildozer import run_init_buildozer_source_entry
from .cli import run_init_cli
from .config import run_init_config
from .context import run_init_context
from .core import run_init_core
from .helpers import run_init_helpers
from .kivy import run_init_kivy
from .logging_setup import run_init_logging_setup
from .tk_gui import run_init_tk_gui

__all__ = [
    # --- source code --
    "run_init_cli",
    "run_init_context",
    "run_init_config",
    "run_init_core",
    "run_init_helpers",
    "run_init_tk_gui",
    "run_init_kivy",
    "run_init_buildozer_source_entry",
    "run_init_init",
    "run_init_main",
    "run_init_logging_setup",
    "run_init_version",
    "run_init_version_num",
]
