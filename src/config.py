"""
Configuration settings for NBSG application
"""

# API Configuration
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
API_TIMEOUT = 10  # seconds
CACHE_TTL = 300   # 5 minutes

# Bengaluru Configuration
BENGALURU_COORDINATES = {
    "latitude": 12.9716,
    "longitude": 77.5946
}

# Traffic Configuration
SURGE_HOURS = (17, 20)  # 5 PM to 8 PM
HIGH_RISK_AREAS = [
    "Silk Board", "Tin Factory", "Electronic City", 
    "Whitefield", "Marathahalli", "Koramangala"
]

# Fare Configuration
BASE_FARE = 30.0      # ₹30 for first 2km
RATE_PER_KM = 15.0    # ₹15 per km after first 2km
BASE_DISTANCE = 2.0   # Base distance in km

# Weather Thresholds
RAIN_THRESHOLD = 0.0      # mm/hour for rain detection
WIND_ALERT_THRESHOLD = 15 # km/h for tree fall alert
TEMP_HOT_THRESHOLD = 30   # °C for hot weather
TEMP_COLD_THRESHOLD = 20  # °C for cold weather

# Historical Weather Averages (Bengaluru)
HISTORICAL_AVERAGES = {
    "temperature": 24.5,
    "wind_speed": 8.2,
    "rain_probability": 0.3,
    "humidity": 65
}

# Seasonal Adjustments
SEASONAL_CONFIG = {
    "monsoon_months": [6, 7, 8, 9],
    "winter_months": [12, 1, 2],
    "summer_months": [3, 4, 5]
}

# UI Configuration
CHAOS_METER_MAX = 10
SCAM_ALERT_THRESHOLD = 50  # percentage
OVERPRICED_THRESHOLD = 25  # percentage

# Application Metadata
APP_VERSION = "1.0.0"
APP_NAME = "Namma Bengaluru Survival Guide"
APP_DESCRIPTION = "Mission Control Dashboard for Surviving Bengaluru's Unique Ecosystem"