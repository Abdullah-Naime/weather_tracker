import requests


def get_city():
    while True:
        user_input = input("Enter city: ")
        cleaned_city = user_input.strip()
        
        if cleaned_city:
            return cleaned_city
        
        print("City cannot be empty. Please try again.\n")


def fetch_weather(city_name):
    # 1. Get latitude & longitude for the city name
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
    geo_response = requests.get(geo_url).json()

    # Check if the city was found
    if not geo_response.get("results"):
        return None

    location = geo_response["results"][0]
    lat = location["latitude"]
    lon = location["longitude"]
    display_name = location["name"]

    # 2. Fetch real weather using latitude & longitude
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m"
    weather_response = requests.get(weather_url).json()

    current = weather_response["current"]

    # 3. Format the API response into our familiar dictionary
    return {
        "city": display_name,
        "temperature": round(current["temperature_2m"]),
        "feels_like": round(current["apparent_temperature"]),
        "humidity": current["relative_humidity_2m"],
        "wind_speed": round(current["wind_speed_10m"]),
        "condition": "Live Data"
    }


def display_weather(data):
    if not data:
        print("\nCity not found. Please check the spelling.")
        return

    print("\nWeather Information")
    print("----------------------------------------")
    print(f"City: {data['city']}")
    print(f"Temperature: {data['temperature']}°C")
    print(f"Feels Like: {data['feels_like']}°C")
    print(f"Humidity: {data['humidity']}%")
    print(f"Wind Speed: {data['wind_speed']} km/h")
    print(f"Condition: {data['condition']}")
    print("----------------------------------------")


def main():
    print("========================================")
    print("             WEATHER TRACKER            ")
    print("========================================\n")
    
    city = get_city()
    print(f"\nFetching live weather for {city}...")
    
    weather_data = fetch_weather(city)
    display_weather(weather_data)


if __name__ == "__main__":
    main()

