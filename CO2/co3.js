"""
CO₂ Emissions Toolkit with Visualization
----------------------------------------
Adds pie chart and bar chart outputs to the emissions breakdown.
"""

import csv
import matplotlib.pyplot as plt
from dataclasses import dataclass
from typing import Dict

# -----------------------------
# Emission Factors (kg CO₂/unit)
# -----------------------------
@dataclass
class EmissionFactors:
    car_per_km: float = 0.192
    bus_per_km: float = 0.105
    train_per_km: float = 0.041
    flight_short_per_km: float = 0.158
    flight_long_per_km: float = 0.106
    electricity_per_kwh: float = 0.45
    natural_gas_per_therm: float = 5.31
    beef_per_kg: float = 27.0
    chicken_per_kg: float = 6.9
    vegetables_per_kg: float = 2.0
    dairy_per_kg: float = 3.2
    landfill_per
