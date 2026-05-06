import array
import fcntl
import termios
import matplotlib

matplotlib.use("kitcat")

import matplotlib.pyplot as _plt
from matplotlib.pyplot import *  # noqa: F401, F403
from matplotlib import rcParams  # noqa: F401

_fit_terminal = False


def configure(theme=None, transparent=False, fit_terminal=False):
    global _fit_terminal
    _fit_terminal = fit_terminal
    if theme is not None:
        _plt.style.use(theme)
    if transparent:
        _plt.rcParams["legend.framealpha"] = 0


def _terminal_figsize(dpi=100):
    try:
        with open("/dev/tty") as tty:
            buf = array.array("H", [0, 0, 0, 0])
            fcntl.ioctl(tty, termios.TIOCGWINSZ, buf)
        _, _, px_w, px_h = buf
        if px_w > 0 and px_h > 0:
            return px_w / dpi, px_h / dpi
    except OSError:
        pass
    return 12, 8


def subplots(*args, figsize=None, **kwargs):
    if figsize is None and _fit_terminal:
        figsize = _terminal_figsize()
    return _plt.subplots(*args, figsize=figsize, **kwargs)


configure()
