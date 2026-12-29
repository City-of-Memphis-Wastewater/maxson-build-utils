# src/maxson_build_utils/console_multiplex.py

# move this to a dedicated library, or maybe it can be carried in blindwindow itself, but thats a lot of fallow code to lug around.
# libraries just to import and check other libraries, nice
# Basically if you forget to add an extra your stuff will still work

from __future__ import annotations

from enum import Enum

RichConsole=None
try:
    from rich.console import Console as RichConsole
except ImportError:
    pass

BlindwindowConsole=None
try:
    from blindwindow.core import Console as BlindwindowConsole
except ImportError:
    pass

#CONSOLE = get_console_multiplexed(force=None, avoid=None, order=None)
CONSOLE = get_console(force=None, avoid=None, order=None)
ConsoleTypeDynamic = _console_typing()

def _console_multiplex_check(
    force: ConsoleMultiplex | None = None,  # single
    avoid: set[ConsoleMultiplex] | None = None,  # set
    order: list[ConsoleMultiplex] | None = None,  # ordered list
):
    if BlindwindowConsole:
        return ConsoleMultiplex.BW
    elif RichConsole:
        return ConsoleMultiplex.RICH
    else:
        return ConsoleMultiplex.NONE
        
def _console_typing():
    if BlindwindowConsole:
        return ConsoleMultiplex.BW
    elif RichConsole:
        return ConsoleMultiplex.RICH
    else:
        return ConsoleMultiplex.NONE


class ConsoleMultiplex(str, Enum):
    RICH = "rich"
    BW = "blindwindow"
    NONE = "none"


def _get_consoles_by_console_multiplex(
    console_multiplex: ConsoleMultiplex = ConsoleMultiplex.NONE,
) -> tuple[
    ConsoleTypeDynamic, ConsoleTypeDynamic
]:  # all types are rich.console.Console, but we should probabky have a dummy type in case the rich import fails? or that would defeat thw purpose of type checking. mayne rich should be required, unless there is a non-rich Console, but that might be beyond the bounds of this design, which relies in rich.
    """Return console_stderr and console_stdout in tuple"""
    if console_multiplex == ConsoleMultiplex.RICH:
        from rich.console import Console

        console_stderr = Console(stderr=True)
        console_stdout = Console(stderr=False)
    elif console_multiplex == ConsoleMultiplex.BW:
        from blindwindow.core import Console

        console_stderr = Console(stderr=True, tee_sys=True)
        console_stdout = Console(stderr=False, tee_sys=True)
    elif console_multiplex == ConsoleMultiplex.NONE:
        console_stderr = None
        console_stdout = None
    else:
        console_stderr = None
        console_stdout = None
    return console_stderr, console_stdout


def get_consoles(
    force: ConsoleMultiplex | None = None,  # single
    avoid: set[ConsoleMultiplex] = {},  # set
    order: list[ConsoleMultiplex] = [],  # ordered list
) -> tuple[ConsoleTypeDynamic,ConsoleTypeDynamic]:  # matching signatures with _console_multiplex_check() is brittle?
    console_multiplex = _console_multiplex_check(
        force=force,
        avoid=avoid,
        order=order,
    )
    return _get_consoles_by_console_multiplex(console_multiplex)


def demo():
    console_stderr, console_stdout = get_consoles()
