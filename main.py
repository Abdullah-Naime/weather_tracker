import requests

# These are the weather codes used by Open-Meteo.
# I just mapped them to normal words so they are easier to understand.
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Depositing rime fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    80: "Slight rain showers", 81: "Moderate rain showers", 82: "Violent rain showers",
    95: "Thunderstorm", 96: "Thunderstorm with slight hail", 99: "Thunderstorm with heavy hail"
}


def get_city():
    # Keep asking until the user actually enters something
    while True:
        user_input = input("Enter city (or type 'exit' to quit): ")
        cleaned_city = user_input.strip()
        
        if cleaned_city:
            return cleaned_city
        
        print("City cannot be empty. Please try again.\n")


def fetch_weather(city_name):
    try:
        # First we need to find the city coordinates.
        # The weather API needs latitude and longitude to work.
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        geo_response = requests.get(geo_url, timeout=5).json()

        # If nothing comes back, the city probably wasn't found
        if not geo_response.get("results"):
            return None

        location = geo_response["results"][0]
        lat, lon, display_name = location["latitude"], location["longitude"], location["name"]

        # Now that we have the coordinates, get the current weather.
        # Only asking for the values that we actually need here.
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,weather_code"
        weather_response = requests.get(weather_url, timeout=5).json()
        current = weather_response["current"]

        # The API gives us a number for the weather condition.
        # This changes that number into something a person can read.
        code = current.get("weather_code", 0)
        condition = WEATHER_CODES.get(code, "Unknown")

        return {
            "city": display_name,
            "temperature": round(current["temperature_2m"]),
            "feels_like": round(current["apparent_temperature"]),
            "humidity": current["relative_humidity_2m"],
            "wind_speed": round(current["wind_speed_10m"]),
            "condition": condition
        }

    # If the internet/API is not working, dont let the whole program crash
    except requests.exceptions.RequestException:
        print("\n[Network Error]: Unable to connect to weather service. Check your internet connection.")
        return None


def display_weather(data):
    # This means either the city wasn't found or the request failed
    if not data:
        print("\nCity not found or request failed. Please check spelling and try again.\n")
        return

    # Just printing everything in a simple format so it looks cleaner
    print("\nWeather Information")
    print("----------------------------------------")
    print(f"City: {data['city']}")
    print(f"Temperature: {data['temperature']}°C")
    print(f"Feels Like: {data['feels_like']}°C")
    print(f"Humidity: {data['humidity']}%")
    print(f"Wind Speed: {data['wind_speed']} km/h")
    print(f"Condition: {data['condition']}")
    print("----------------------------------------\n")


def main():
    # Small heading for the program
    print("========================================")
    print("             WEATHER TRACKER            ")
    print("========================================\n")
    
    # The program keeps running so the user can check more than one city
    while True:
        city = get_city()
        
        # User can type exit whenever they want to stop the program
        if city.lower() == "exit":
            print("\nThank you for using Weather Tracker. Goodbye!")
            break

        print(f"\nFetching live weather for {city}...")
        
        # Get the weather data and then show it to the user
        weather_data = fetch_weather(city)
        display_weather(weather_data)


# This makes sure main() only runs when this file is run directly
if __name__ == "__main__":
    main()
