# 🌤️ Weather App

A modern, lightweight weather application built with Python and CustomTkinter. Get real-time weather information for any city worldwide with a clean, intuitive interface.


## ✨ Features

- 🌍 **Global Coverage** - Search weather for any city worldwide
- ⏳ **Loading Indicators** - Smooth loading states with visual feedback
- 🎨 **Modern UI** - Clean, dark-themed interface built with CustomTkinter
- 📊 **Detailed Information** - Temperature, humidity, wind speed, and weather description
- 🚀 **Lightweight** - Fast and responsive application
- 📦 **Standalone Executable** - Build as .exe for easy distribution


## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenWeatherMap API key (free)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Get your free API key:
   - Visit [OpenWeatherMap API](https://openweathermap.org/api)
   - Sign up for a free account
   - Copy your API key

4. Configure the app:
   - Open `config.py`
   - Replace `YOUR_API_KEY_HERE` with your actual API key

5. Run the application:
```bash
python weather_app.py
```

## 🏗️ Project Structure

```
weather-app/
│
├── weather_app.py          # Main application & UI
├── weather_service.py      # Weather API service handler
├── config.py              # Configuration settings
├── build_exe.py           # Build script for .exe
├── requirements.txt       # Python dependencies
│
├── README.md             # Project documentation
└── BUILD_INSTRUCTIONS.md # Detailed build guide
```

## 📦 Building Standalone Executable

### Automated Build

```bash
python build_exe.py
```

### Manual Build

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name=WeatherApp weather_app.py
```

Your executable will be in the `dist/` folder.

**Note:** When distributing the .exe, include `config.py` in the same directory.

## 🎨 Customization

### Change Theme

Edit `config.py`:

```python
APP_CONFIG = {
    'theme': 'dark',        # Options: 'dark', 'light', 'system'
    'color_theme': 'blue'   # Options: 'blue', 'green', 'dark-blue'
}
```

### Modify Window Size

```python
APP_CONFIG = {
    'window_size': '500x600'  # Adjust as needed
}
```

### Add More Weather Data

Extend `_parse_weather_data()` in `weather_service.py`:

```python
'pressure': f"{raw_data['main']['pressure']} hPa",
'visibility': f"{raw_data['visibility'] / 1000} km"
```

## 🛠️ Technologies Used

- **[Python](https://www.python.org/)** - Core programming language
- **[CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)** - Modern UI framework
- **[Requests](https://requests.readthedocs.io/)** - HTTP library for API calls
- **[OpenWeatherMap API](https://openweathermap.org/api)** - Weather data provider
- **[PyInstaller](https://www.pyinstaller.org/)** - Executable packaging

## 📝 Architecture

The application follows a clean, modular architecture:

- **weather_app.py** - Handles UI rendering and user interactions
- **weather_service.py** - Manages API communication and data processing
- **config.py** - Centralized configuration management

This separation ensures:
- Easy maintenance and updates
- Clear separation of concerns
- Simple testing and debugging
- Straightforward customization

## 🐛 Troubleshooting

### "City not found" error
- Verify city name spelling
- Try adding country code: `London,UK`
- Check internet connection

### API Key issues
- Ensure API key is correctly copied in `config.py`
- Verify API key is active on OpenWeatherMap
- Check for extra spaces around the key

### Import errors
```bash
pip install --upgrade -r requirements.txt
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

Abubakar Oluwatobi

## 🙏 Acknowledgments

- [OpenWeatherMap](https://openweathermap.org/) for providing the weather API
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the modern UI framework
- All contributors who help improve this project

---

⭐ If you found this project helpful, please give it a star!
