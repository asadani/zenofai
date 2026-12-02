"""The Zen of GenAI. Like ``import this``, importing prints the principles.

Set the environment variable ZENOFAI_QUIET=1 to import without printing,
e.g. when using ``zenofai.PRINCIPLES`` as data.
"""

import os
import sys

from .principles import PRINCIPLES, THEMES, Principle, by_theme, get
from .render import concise as _concise

__version__ = "0.2.0"
__author__ = "Anuj Sadani"
__all__ = ["PRINCIPLES", "THEMES", "Principle", "by_theme", "get", "ZEN_CONCISE"]

ZEN_CONCISE = _concise()


def _running_cli() -> bool:
    # `zenofai ...` console script, or `python -m zenofai ...`: the CLI prints instead.
    if os.path.basename(sys.argv[0] or "").split(".")[0] == "zenofai":
        return True
    orig = getattr(sys, "orig_argv", None)  # Python 3.10+
    if orig and "-m" in orig:
        i = orig.index("-m")
        return i + 1 < len(orig) and orig[i + 1] == "zenofai"
    return False


if not os.environ.get("ZENOFAI_QUIET") and not _running_cli():
    print(ZEN_CONCISE)
