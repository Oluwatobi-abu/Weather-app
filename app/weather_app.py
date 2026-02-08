"""
Simple Weather Application
Built with CustomTkinter for a clean, modern UI
"""

import customtkinter as ctk
import threading
from weather_service import WeatherService
from config import APP_CONFIG

class WeatherApp:
    def __init__(self):
        # Initialize the main window
        self.window = ctk.CTk()
        self.window.title(APP_CONFIG['app_name'])
        self.window.geometry(APP_CONFIG['window_size'])
        
        # Set color theme
        ctk.set_appearance_mode(APP_CONFIG['theme'])
        ctk.set_default_color_theme(APP_CONFIG['color_theme'])
        
        # Initialize weather service
        self.weather_service = WeatherService()
        
        # Build the UI
        self.setup_ui()
    
    def setup_ui(self):
        """Create all UI elements"""
        # Main container
        self.main_frame = ctk.CTkFrame(self.window)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Title
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="🌤️ Weather App",
            font=("Arial", 28, "bold")
        )
        self.title_label.pack(pady=20)
        
        # City input section
        self.input_frame = ctk.CTkFrame(self.main_frame)
        self.input_frame.pack(pady=10)
        
        self.city_entry = ctk.CTkEntry(
            self.input_frame,
            placeholder_text="Enter city name...",
            width=250,
            font=("Arial", 14)
        )
        self.city_entry.pack(side="left", padx=5)
        self.city_entry.bind("<Return>", lambda e: self.get_weather())
        
        self.search_button = ctk.CTkButton(
            self.input_frame,
            text="Get Weather",
            command=self.get_weather,
            width=120,
            font=("Arial", 14)
        )
        self.search_button.pack(side="left", padx=5)
        
        # Weather display section
        self.weather_frame = ctk.CTkFrame(self.main_frame)
        self.weather_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Location label
        self.location_label = ctk.CTkLabel(
            self.weather_frame,
            text="",
            font=("Arial", 20, "bold")
        )
        self.location_label.pack(pady=10)
        
        # Temperature label
        self.temp_label = ctk.CTkLabel(
            self.weather_frame,
            text="",
            font=("Arial", 48, "bold")
        )
        self.temp_label.pack(pady=10)
        
        # Description label
        self.desc_label = ctk.CTkLabel(
            self.weather_frame,
            text="",
            font=("Arial", 16)
        )
        self.desc_label.pack(pady=5)
        
        # Details frame
        self.details_frame = ctk.CTkFrame(self.weather_frame)
        self.details_frame.pack(pady=15)
        
        self.humidity_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=("Arial", 14)
        )
        self.humidity_label.pack(pady=5)
        
        self.wind_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=("Arial", 14)
        )
        self.wind_label.pack(pady=5)
    
    def show_loading(self):
        """Display loading spinner"""
        self.location_label.configure(text="")
        self.temp_label.configure(text="⏳")
        self.desc_label.configure(text="Loading weather data...")
        self.humidity_label.configure(text="")
        self.wind_label.configure(text="")
        
        # Disable button during loading
        self.search_button.configure(state="disabled", text="Loading...")
        self.city_entry.configure(state="disabled")
    
    def hide_loading(self):
        """Hide loading spinner"""
        # Re-enable button
        self.search_button.configure(state="normal", text="Get Weather")
        self.city_entry.configure(state="normal")
    
    def get_weather(self):
        """Fetch and display weather data"""
        city = self.city_entry.get().strip()
        
        if not city:
            self.show_error("Please enter a city name")
            return
        
        # Show loading state
        self.show_loading()
        
        # Fetch weather in background thread (keeps UI responsive)
        thread = threading.Thread(target=self._fetch_weather_thread, args=(city,))
        thread.daemon = True
        thread.start()
    
    def _fetch_weather_thread(self, city):
        """Background thread to fetch weather data"""
        # Get weather data
        weather_data = self.weather_service.fetch_weather(city)
        
        # Update UI on main thread
        self.window.after(0, self._update_ui, weather_data)
    
    def _update_ui(self, weather_data):
        """Update UI with fetched data"""
        self.hide_loading()
        
        if not weather_data:
            self.show_error("Something went wrong")
        elif "error" in weather_data:
            self.show_error(weather_data["error"].capitalize())
        else:
            self.display_weather(weather_data)
    
    def display_weather(self, data):
        """Update UI with weather information"""
        self.location_label.configure(text=data['location'])
        self.temp_label.configure(text=data['temperature'])
        self.desc_label.configure(text=data['description'])
        self.humidity_label.configure(text=f"💧 Humidity: {data['humidity']}")
        self.wind_label.configure(text=f"💨 Wind: {data['wind_speed']}")
    
    def show_error(self, message):
        """Display error message"""
        self.location_label.configure(text="")
        self.temp_label.configure(text="❌")
        self.desc_label.configure(text=message)
        self.humidity_label.configure(text="")
        self.wind_label.configure(text="")
    
    def run(self):
        """Start the application"""
        self.window.mainloop()


if __name__ == "__main__":
    app = WeatherApp()
    app.run()