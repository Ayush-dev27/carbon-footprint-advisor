"""
Emission Factors Module
------------------------
Contains all carbon emission constants used in the application.

Units:
- Transport: kg CO2 per km
- Electricity: kg CO2 per kWh (unit)
- Food: kg CO2 per day
"""

# =========================
# TRANSPORT EMISSION FACTORS
# =========================
# Source: Global average estimates (simplified for hackathon modeling)

TRANSPORT_EMISSIONS = {
    "car": 0.21,        # Petrol car (kg CO2 per km)
    "bike": 0.09,       # Motorcycle (kg CO2 per km)
    "bus": 0.05,        # Public bus (kg CO2 per km per passenger)
    "train": 0.03,      # Metro / Rail (kg CO2 per km per passenger)
    "walk": 0.0,        # Walking
    "cycle": 0.0        # Cycling
}


# =========================
# ELECTRICITY EMISSION FACTOR
# =========================
# Based on India average grid emission factor

ELECTRICITY_EMISSION_FACTOR = 0.82  # kg CO2 per kWh


# =========================
# FOOD EMISSION FACTORS
# =========================
# Average daily diet-based emissions

FOOD_EMISSIONS = {
    "veg": 2.0,         # Vegetarian diet (kg CO2 per day)
    "mixed": 3.0,       # Mixed diet
    "nonveg": 4.5       # High meat consumption
} 