"""
Electricity Emission Module
---------------------------
Calculates carbon emissions based on electricity usage.
"""

from .emission_factors import ELECTRICITY_EMISSION_FACTOR


def calculate_electricity_emission(units: float) -> float:
    """
    Calculate electricity emissions.

    Parameters:
        units (float): Electricity consumption in kWh (units)

    Returns:
        float: Electricity CO2 emissions in kg
    """

    # Validate input
    if units < 0:
        raise ValueError("Electricity units cannot be negative")

    emission = units * ELECTRICITY_EMISSION_FACTOR

    return emission 