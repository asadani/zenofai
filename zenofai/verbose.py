"""``from zenofai import verbose`` prints the verbose edition (kept for 0.1.x users)."""

import os

from .render import verbose as _verbose

VERBOSE_ZEN = _verbose()

if not os.environ.get("ZENOFAI_QUIET"):
    print(VERBOSE_ZEN)
