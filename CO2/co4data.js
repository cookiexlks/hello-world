"""
CO₂ Emissions Toolkit
---------------------
A modular Python system for calculating, reporting, and visualizing CO₂ emissions
across multiple categories: transport, energy, food, and waste.

Features:
- Configurable emission factors
- Modular calculators for each category
- Aggregated reporting with breakdowns
- CSV export for data logging
- Hooks for visualization (matplotlib, seaborn, etc.)
"""

import csv
from dataclasses import dataclass, asdict
from typing import Dict, List

# -----------------------------
# Em
