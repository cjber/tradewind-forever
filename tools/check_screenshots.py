#!/usr/bin/env python3
"""Fail when a gallery capture is older than what it shows (WFA-9, forever_tools.screens).

The gallery images are captures from the game client. The freshness check hashes the model, phrases, widgets and
the simulator scenario that walks the same pages, so a change to any of them asks for new captures.

    python3 tools/check_screenshots.py           # CI: fail on a stale image
    python3 tools/check_screenshots.py --record  # after the captures are retaken
"""

import functools
import sys
from pathlib import Path

try:
    from tools.forever_tools import screens
except ModuleNotFoundError:
    from forever_tools import screens

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/screenshots"
SOURCES = (
    "Core/Model.lua",
    "Core/Report.lua",
    "Locales/enUS.lua",
    "media/Icon.tga",
    "tests/sim/professions_page_scenario.lua",
    "UI/Characters.lua",
    "UI/CraftNow.lua",
    "UI/Format.lua",
    "UI/RowArt.lua",
    "UI/Shopping.lua",
    "UI/Tooltip.lua",
    "UI/Window.lua",
)
SCENES = {
    path.name: functools.partial(screens.files, ROOT, SOURCES)
    for pattern in screens.IMAGES
    for path in sorted(OUT.glob(pattern))
}


if __name__ == "__main__":
    sys.exit(screens.main(OUT, SCENES))
