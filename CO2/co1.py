from dataclasses import dataclass

@dataclass
class EmissionFactors:
    # Units: kg CO2 per unit of activity
    gasoline_per_gallon: float = 8.887        # driving, per gallon of gasoline
    diesel_per_gallon: float = 10.16
    car_per_km: float = 0.192                 # average car, per km
    electricity_per_kwh: float = 0.45         # adjust to local grid intensity
    natural_gas_per_therm: float = 5.31
    flight_short_per_km: float = 0.158        # < 1500 km
    flight_long_per_km: float = 0.106         # >= 1500 km

def co2_drive_by_distance(km: float, factor: float) -> float:
    return km * factor

def co2_drive_by_fuel(gallons: float, factor: float) -> float:
    return gallons * factor

def co2_electricity(kwh: float, factor: float) -> float:
    return kwh * factor

def co2_flight(km: float, short_factor: float, long_factor: float, threshold_km: int = 1500) -> float:
    return (km * short_factor) if km < threshold_km else (km * long_factor)

def format_kg_tonnes(kg: float) -> str:
    tonnes = kg / 1000
    return f"{kg:.2f} kg CO2 ({tonnes:.3f} t)"

def example():
    factors = EmissionFactors()

    # Example activities (customize these)
    monthly_km_driven = 800
    gasoline_used_gallons = 30
    monthly_kwh = 350
    flight_distance_km = 2200

    total = 0.0
    parts = {}

    parts['Driving (km)'] = co2_drive_by_distance(monthly_km_driven, factors.car_per_km)
    parts['Driving (fuel)'] = co2_drive_by_fuel(gasoline_used_gallons, factors.gasoline_per_gallon)
    parts['Electricity'] = co2_electricity(monthly_kwh, factors.electricity_per_kwh)
    parts['Flight'] = co2_flight(flight_distance_km, factors.flight_short_per_km, factors.flight_long_per_km)

    total = sum(parts.values())

    print("CO₂ emissions breakdown:")
    for name, kg in parts.items():
        print(f"- {name}: {format_kg_tonnes(kg)}")
    print(f"\nTotal: {format_kg_tonnes(total)}")

if __name__ == "__main__":
    example()
