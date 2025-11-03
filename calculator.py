def calculate_footprint(transport_km, electricity_kwh, veg):
    TRANSPORT_FACTOR = 0.12      # CO2 per km
    ELECTRICITY_FACTOR = 0.7     # CO2 per kWh
    VEG_FACTOR = 2.0             # CO2 per veg meal (less than meat)

    total = (
        transport_km * TRANSPORT_FACTOR +
        electricity_kwh * ELECTRICITY_FACTOR +
        veg * VEG_FACTOR
    )
    return round(total, 2)
