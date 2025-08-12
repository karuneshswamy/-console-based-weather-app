import requests
import json

def get_weather(api_key, city):
    """
    Fetches and displays weather data for a given city using the OpenWeatherMap API.
    """
    # Base URL for the OpenWeatherMap API's current weather data endpoint
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    # Parameters for the API request:
    # 'q' is the city name
    # 'appid' is your unique API key
    # 'units=metric' gets the temperature in Celsius
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric' 
    }

    try:
        # Make the GET request to the API
        response = requests.get(base_url, params=params) #-->the server req is stored in the response
        
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status() 
        
        # Convert the JSON response into a Python dictionary
        weather_data = response.json() 
        #The .json() method parses this JSON string and converts it directly into a Python dictionary
        
        # --- Extract relevant data ---
        # Main weather description (e.g., 'Clouds', 'Clear')
        weather_description = weather_data['weather'][0]['description'].title()
        
        # Temperature in Celsius
        temperature = weather_data['main']['temp']
        
        # "Feels like" temperature
        feels_like = weather_data['main']['feels_like']
        
        # Humidity percentage
        humidity = weather_data['main']['humidity']
        
        # Wind speed in km/h (API provides m/s, so we convert)
        wind_speed_ms = weather_data['wind']['speed']
        wind_speed_kmh = wind_speed_ms * 3.6

        # --- Display the formatted weather information ---
        print("\n" + "="*30)
        print(f"Weather in {city.title()}:")
        print(f"  Description: {weather_description}")
        print(f"  Temperature: {temperature:.1f}°C")
        print(f"  Feels Like:  {feels_like:.1f}°C")
        print(f"  Humidity:    {humidity}%")
        print(f"  Wind Speed:  {wind_speed_kmh:.1f} km/h")
        print("="*30 + "\n")

    except requests.exceptions.HTTPError:
        # Use the status code from the response to give a specific error
        if response.status_code == 401:
            print("Error: Authentication failed. Please check your API key.")
        elif response.status_code == 404:
            print(f"Error: City '{city}' not found. Please check the spelling.")
        else:
            print(f"An HTTP error occurred: Status Code {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("A connection error occurred. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("The request timed out while trying to connect to the server.")
    except requests.exceptions.RequestException as err:
        print(f"An unexpected error occurred: {err}")
    except KeyError:
        print("Error: Could not parse weather data. The API response format may have changed.")


if __name__ == "__main__":
    # Your API key is now added to the script.
    API_KEY = "c03b0a05986e8a3fb049c947c692c239" 
    
    # This check ensures the user has replaced the placeholder key.
    if API_KEY == "YOUR_API_KEY_HERE":
        print("Error: Please replace 'YOUR_API_KEY_HERE' with your actual OpenWeatherMap API key in the script.")
    else:
        city_name = input("Enter a city name to get the weather forecast: ")
        if city_name:
            get_weather(API_KEY, city_name)
        else:
            print("Please enter a city name.")
