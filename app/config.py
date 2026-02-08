"""
Configuration File
All app settings in one place - easy to modify!
"""

# App Settings
APP_CONFIG = {
    'app_name': 'Weather App',
    'window_size': '500x600',
    'theme': 'dark',  # Options: 'dark', 'light', 'system'
    'color_theme': 'blue'  # Options: 'blue', 'green', 'dark-blue'
}

# API Settings
API_CONFIG = {
    'api_key': 'YOUR_API_KEY_HERE',
    'base_url': 'https://api.openweathermap.org/data/2.5/weather'
}

# UI Colors (optional - for further customization)
COLORS = {
    'background': '#2b2b2b',
    'text': '#ffffff',
    'accent': '#1f538d'
}