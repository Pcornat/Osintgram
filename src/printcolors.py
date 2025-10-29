import sys
from typing import TextIO

BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE = range(8)


def has_colours(stream: TextIO) -> bool:
    """

    :param stream:
    :return:
    """
    if not hasattr(stream, "isatty"):
        return False
    elif not stream.isatty():
        return False
    try:
        import curses

        curses.setupterm()
        return curses.tigetnum("colors") > 2
    except Exception:
        return False


_check_has_colours = has_colours(sys.stdout)


def printout(text: str, colour: int = WHITE) -> None:
    """

    :param text:
    :param colour:
    """
    if _check_has_colours:
        seq = "\x1b[1;%dm" % (30 + colour) + text + "\x1b[0m"
        sys.stdout.write(seq)
    else:
        sys.stdout.write(text)
    sys.stdout.flush()
