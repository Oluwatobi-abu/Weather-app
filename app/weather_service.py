"""
Weather Service Module
Handles fetching weather data from OpenWeatherMap API
"""

import requests
from config import API_CONFIG

class WeatherService:
    def __init__(self):
        self.api_key = API_CONFIG['api_key']
        self.base_url = API_CONFIG['base_url']
    
    def fetch_weather(self, city):
        """
        Fetch weather data for a given city
        
        Args:
            city (str): Name of the city (can include country code like "Paris,FR")
            
        Returns:
            dict: Weather data or error message
        """
        try:
            # 🌍 Auto-detect: Use city as-is (works worldwide!)
            # Users can type "Lagos" or "Lagos,NG" or "Paris,FR"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }

            response = requests.get(self.base_url, params=params)

            # ✅ Return parsed data when successful
            if response.status_code == 200:
                data = response.json()
                return self._parse_weather_data(data)
            else:
                # ❌ Return error message when request fails
                error_message = response.json().get("message", "City not found")
                return {"error": error_message}

        except Exception as e:
            print(f"Error fetching weather: {e}")
            return {"error": "Connection error. Please check your internet."}
    
    def _parse_weather_data(self, raw_data):
        """
        Parse raw API data into a clean format
        
        Args:
            raw_data (dict): Raw data from API
            
        Returns:
            dict: Parsed weather information
        """
        try:
            weather_info = {
                'location': f"{raw_data['name']}, {raw_data['sys']['country']}",
                'temperature': f"{round(raw_data['main']['temp'])}°C",
                'description': raw_data['weather'][0]['description'].title(),
                'humidity': f"{raw_data['main']['humidity']}%",
                'wind_speed': f"{round(raw_data['wind']['speed'] * 3.6)} km/h",
                'feels_like': f"{round(raw_data['main']['feels_like'])}°C"
            }
            return weather_info
        except KeyError as e:
            print(f"Error parsing weather data: {e}")
            return {"error": "Unable to parse weather data"}