# src/maxson_build_utils/scaffold/source/version.py
from __future__ import annotations

import logging
from pathlib import Path

from ...helpers import WriteResult, write_str_to_file
from ...pyproject import MaxsonPyProject

logger = logging.getLogger(__name__)

RAW_VERSION_FILE_STR = """
# src/__IMPORT_NAME__/_version.py
from pathlib import Path
from .context import APP_NAME
def get_version() -> str:
    try:
        version_file = Path(__file__).parent / "VERSION"
        if version_file.exists():
            return version_file.read_text(encoding="utf-8").strip()
    except Exception:
        pass

    # Try metadata (Installed)
    try:
        from importlib.metadata import version, PackageNotFoundError
        return version(APP_NAME)
    except (ImportError, PackageNotFoundError):
        pass


    return "0.0.0-unknown"

__version__ = get_version()
"""

RAW_VERSION_NUM_STR = """0.1.0

"""


def run_init_version(
    root_dir: Path | str | None = None,
    overwrite: bool = False,
) -> WriteResult:
    pyproject = MaxsonPyProject(root_dir)

    raw_version_str = RAW_VERSION_FILE_STR.replace("__IMPORT_NAME__", pyproject.import_name)
    return write_str_to_file(pyproject.package_dir / "_version.py", text=raw_version_str)


def run_init_version_num(
    root_dir: Path | str | None = None,
    overwrite: bool = False,
) -> WriteResult:
    pyproject = MaxsonPyProject(root_dir)

    raw_version_num_str = RAW_VERSION_NUM_STR.replace("__IMPORT_NAME__", pyproject.import_name)
    return write_str_to_file(pyproject.package_dir / "VERSION", text=raw_version_num_str)
