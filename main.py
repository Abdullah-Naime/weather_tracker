import requests


def get_city():
    while True:
        user_input = input("Enter city: ")
        cleaned_city = user_input.strip()
        
        if cleaned_city:
            return cleaned_city
        
        print("City cannot be empty. Please try again.\n")


def fetch_weather(city_name):
    try:
        # 1. Get latitude & longitude with a 5-second timeout
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        geo_response = requests.get(geo_url, timeout=5).json()

        # Handle invalid/unknown city
        if not geo_response.get("results"):
            return None

        location = geo_response["results"][0]
        lat = location["latitude"]
        lon = location["longitude"]
        display_name = location["name"]

        # 2. Fetch live weather
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m"
        weather_response = requests.get(weather_url, timeout=5).json()
        current = weather_response["current"]

        return {
            "city": display_name,
            "temperature": round(current["temperature_2m"]),
            "feels_like": round(current["apparent_temperature"]),
            "humidity": current["relative_humidity_2m"],
            "wind_speed": round(current["wind_speed_10m"]),
            "condition": "Live Data"
        }

    except requests.exceptions.RequestException:
        print("\n[Network Error]: Unable to connect to weather service. Check your internet connection.")
        return None


def display_weather(data):
    if not data:
        print("\nCity not found or request failed. Please check the spelling and try again.")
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
