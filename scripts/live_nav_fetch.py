"""
Canonical Live NAV Fetch Entrypoint (scripts/live_nav_fetch.py)
Delegates to the root live_nav_fetch.py module.
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from live_nav_fetch import main

if __name__ == "__main__":
    main()
