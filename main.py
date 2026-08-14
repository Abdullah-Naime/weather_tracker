
def get_city():
    while True:
        # Ask for city name
        user_input = input("Enter city: ")
        
        # Remove extra spaces before and after
        cleaned_city = user_input.strip()
        
        # Check if user actually typed a city name
        if cleaned_city:
            return cleaned_city
        
        # If empty, warn and loop back
        print("City cannot be empty. Please try again.\n")

def main():
    # Print the program banner
    print("========================================")
    print("             WEATHER TRACKER            ")
    print("========================================\n")
    
    # Get a valid city from the user
    city = get_city()
    
    # Show searching status message
    print(f"\nSearching weather for {city}...")

if __name__ == "__main__":
    main()


