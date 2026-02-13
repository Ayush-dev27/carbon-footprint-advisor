"""
Carbon Footprint Calculator
---------------------------
Main engine that combines transport, electricity,
and food emissions into a total carbon footprint.
"""

from .transport import calculate_transport_emission
from .electricity import calculate_electricity_emission
from .food import calculate_food_emission 

LOW_THRESHOLD = 5
MODERATE_THRESHOLD = 12 


def calculate_total_emission(data: dict) -> dict:
    """
    Calculate total carbon footprint.

    Expected data format:
    {
        "transport_mode": str,
        "distance_km": float,
        "electricity_units": float,
        "diet": str
    }

    Returns:
        dict: Category-wise and total emissions (kg CO2)
    """

    # Extract inputs
    transport_mode = data.get("transport_mode", "walk")
    distance_km = data.get("distance_km", 0)
    electricity_units = data.get("electricity_units", 0)
    diet = data.get("diet", "veg")

    # Calculate individual emissions
    transport_emission = calculate_transport_emission(
        transport_mode,
        distance_km
    )

    electricity_emission = calculate_electricity_emission(
        electricity_units
    )

    food_emission = calculate_food_emission(
        diet
    )

    total_emission = (
        transport_emission +
        electricity_emission +
        food_emission
    )

    # Optional monthly estimate (hackathon bonus)
    monthly_estimate = total_emission * 30 

    # Avoid division by zero
    if total_emission > 0:
        transport_pct = (transport_emission / total_emission) * 100
        electricity_pct = (electricity_emission / total_emission) * 100
        food_pct = (food_emission / total_emission) * 100
    else:
        transport_pct = electricity_pct = food_pct = 0

    # Carbon level classification
    if total_emission < LOW_THRESHOLD:
        carbon_level = "Low"
    elif total_emission < MODERATE_THRESHOLD:
        carbon_level = "Moderate"
    else:
        carbon_level = "High"
    
    return {
        "transport": round(transport_emission, 2),
        "electricity": round(electricity_emission, 2),
        "food": round(food_emission, 2),

        "transport_pct": round(transport_pct, 1),
        "electricity_pct": round(electricity_pct, 1),
        "food_pct": round(food_pct, 1),

        "total_daily": round(total_emission, 2),
        "total_monthly": round(monthly_estimate, 2),
        "carbon_level": carbon_level
    } 