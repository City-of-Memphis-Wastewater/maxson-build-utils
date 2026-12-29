# src/maxson_build_utils/scaffold/icons.py
from __future__ import annotations

import logging
from pathlib import Path

from ...helpers import WriteResult  # , write_str_to_file
from ...icons import bundled_icons, copy_stock_icons
from ...pyproject import MaxsonPyProject

logger = logging.getLogger(__name__)

"""
"""


def run_init_icons(
    dst: Path | str | None = None,
    root_dir: Path | str | None = None,
    overwrite: bool = False,
) -> list[WriteResult]:
    # We need a way to encourage used to add refs to their tools.maxson-build-utils.icons section, but we do not do a magi write

    if dst is None:
        pyproject = MaxsonPyProject(root_dir)
        dst = pyproject.icons_dir

    dst = Path(dst)

    if dst.resolve() == Path(bundled_icons()).resolve():
        logger.debug("Stock icon destination is the bundled icon directory; nothing to copy.")
        return []

    # Safely forwards the destination and your execution-wide overwrite parameter
    return copy_stock_icons(dst=dst, overwrite=overwrite)
