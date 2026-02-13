"""
Transport Emission Module
-------------------------
Calculates carbon emissions based on transport mode and distance traveled.
"""

from .emission_factors import TRANSPORT_EMISSIONS


def calculate_transport_emission(mode: str, distance_km: float) -> float:
    """
    Calculate transport emissions.

    Parameters:
        mode (str): Mode of transport (car, bike, bus, train, walk, cycle)
        distance_km (float): Distance traveled in kilometers

    Returns:
        float: Transport CO2 emissions in kg
    """

    # Normalize input (avoid case issues like "Car" vs "car")
    mode = mode.lower()

    # Validate transport mode
    if mode not in TRANSPORT_EMISSIONS:
        raise ValueError(f"Invalid transport mode: {mode}")

    # Validate distance
    if distance_km < 0:
        raise ValueError("Distance cannot be negative")

    emission_factor = TRANSPORT_EMISSIONS[mode]
    emission = emission_factor * distance_km

    return emission 