from core.calculator import calculate_total_emission

user_data = {
    "transport_mode": "car",
    "distance_km": 20,
    "electricity_units": 5,
    "diet": "nonveg"
}

result = calculate_total_emission(user_data)

print("Carbon Footprint Breakdown:")
print(result) 