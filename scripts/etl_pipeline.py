"""
Canonical ETL Pipeline Entrypoint (scripts/etl_pipeline.py)
Delegates to the root master pipeline (run_pipeline.py).
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from run_pipeline import main

if __name__ == "__main__":
    main()
