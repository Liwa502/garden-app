# Gardening advice system

def get_advice(season, plant_type):
    """Return gardening advice based on season and plant type."""
    
    # Dictionary mapping out seasons and plant types to advice
    advice_db = {
        "summer": "Water your plants regularly and provide some shade.\n",
        "winter": "Protect your plants from frost with covers.\n",
        "spring": "Great time to plant new seedlings.\n",
        "autumn": "Prepare soil for the next season.\n",
        "flower": "Use fertiliser to encourage blooms.",
        "vegetable": "Keep an eye out for pests!",
        "herb": "Harvest regularly to promote growth."
    }
    
    # Build advice based on user input
    advice = advice_db.get(season.lower(), "No advice for this season.\n")
    advice += advice_db.get(plant_type.lower(), "No advice for this type of plant.")
    return advice


# Get user input
season = input("Enter the season (summer, winter, spring, autumn): ").strip()
plant_type = input("Enter the plant type (flower, vegetable, herb): ").strip()

# Display advice
print("\nGardening Advice:")
print(get_advice(season, plant_type))
