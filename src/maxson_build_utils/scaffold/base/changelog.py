# src/maxson_build_utils/scaffold/base/changelog.py
from __future__ import annotations

import logging
from pathlib import Path

logger = logging.getLogger(__name__)

from ...helpers import WriteResult, write_str_to_file


def run_init_changelog(overwrite: bool = False) -> WriteResult:
    """Write blank changelog file to docs/CHANGELOG.md"""
    changelog = Path.cwd() / "docs" / "CHANGELOG.md"
    new_changelog = """
# Changelog

All notable changes to this project will be documented in this file.
The format is (read: strives to be) based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [0.1.0] - YYYY-MM-DD
### Added:
-

---
"""
    return write_str_to_file(path=changelog, text=new_changelog, overwrite=overwrite)
