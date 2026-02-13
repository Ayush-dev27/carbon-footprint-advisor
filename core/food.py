"""
Food Emission Module
--------------------
Calculates carbon emissions based on dietary habits.
"""

from .emission_factors import FOOD_EMISSIONS


def calculate_food_emission(diet_type: str) -> float:
    """
    Calculate food-related emissions.

    Parameters:
        diet_type (str): Type of diet (veg, mixed, nonveg)

    Returns:
        float: Food CO2 emissions in kg per day
    """

    # Normalize input
    diet_type = diet_type.lower()

    # Validate diet type
    if diet_type not in FOOD_EMISSIONS:
        raise ValueError(f"Invalid diet type: {diet_type}")

    emission = FOOD_EMISSIONS[diet_type]

    return emission 