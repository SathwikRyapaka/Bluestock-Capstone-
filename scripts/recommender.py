"""
Canonical Fund Recommender Entrypoint (scripts/recommender.py)
Delegates to the root recommender.py module.
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from recommender import main

if __name__ == "__main__":
    main()
