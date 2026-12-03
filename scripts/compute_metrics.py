"""
Canonical Performance & Risk Metrics Entrypoint (scripts/compute_metrics.py)
Runs both Quantitative Performance Attribution and Advanced Risk Analytics.
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from generate_performance_analytics import main as run_performance
from generate_advanced_analytics import run_all as run_advanced


def main() -> None:
    """Computes performance scorecard, alpha/beta, VaR/CVaR, cohorts, and HHI."""
    run_performance()
    run_advanced()


if __name__ == "__main__":
    main()
