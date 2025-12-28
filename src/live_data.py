"""
Live Data Module - Real-Time Weather and Environmental Data
Fetches live weather data for Bengaluru with fallback mechanisms
"""

import requests
from typing import Dict, Optional
from datetime import datetime
from .config import (
    WEATHER_API_URL, API_TIMEOUT, BENGALURU_COORDINATES,
    HISTORICAL_AVERAGES, SEASONAL_CONFIG, RAIN_THRESHOLD,
    WIND_ALERT_THRESHOLD, TEMP_HOT_THRESHOLD, TEMP_COLD_THRESHOLD
)


class LiveDataEngine:
    """
    Handles real-time data fetching for Bengaluru with intelligent fallbacks
    """
    
    def __init__(self):
        # Bengaluru coordinates from config
        self.bengaluru_lat = BENGALURU_COORDINATES["latitude"]
        self.bengaluru_lon = BENGALURU_COORDINATES["longitude"]
        
        # API configuration
        self.weather_api_url = WEATHER_API_URL
        
        # Historical averages for fallback
        self.historical_averages = HISTORICAL_AVERAGES
        
        # Seasonal adjustments for more realistic fallbacks
        self.seasonal_adjustments = SEASONAL_CONFIG
    
    def get_bengaluru_weather(self) -> Dict:
        """
        Fetch live weather data for Bengaluru with intelligent fallback
        
        Returns:
            Dict with is_raining (bool), temperature (float), wind_speed (float)
        """
        try:
            # Attempt to fetch live data from Open-Meteo API
            live_data = self._fetch_live_weather()
            if live_data:
                return live_data
        except Exception as e:
            print(f"Live weather API failed: {e}")
        
        # Fallback to historical average with seasonal intelligence
        return self._get_historical_fallback()
    
    def _fetch_live_weather(self) -> Optional[Dict]:
        """
        Fetch live weather data from Open-Meteo API
        """
        try:
            params = {
                "latitude": self.bengaluru_lat,
                "longitude": self.bengaluru_lon,
                "current": ["temperature_2m", "precipitation", "wind_speed_10m", "relative_humidity_2m"],
                "timezone": "Asia/Kolkata",
                "forecast_days": 1
            }
            
            response = requests.get(self.weather_api_url, params=params, timeout=API_TIMEOUT)
            response.raise_for_status()
            
            data = response.json()
            current_weather = data.get("current", {})
            
            # Extract relevant data with fallbacks
            temperature = current_weather.get("temperature_2m")
            precipitation = current_weather.get("precipitation", 0)
            wind_speed = current_weather.get("wind_speed_10m")
            humidity = current_weather.get("relative_humidity_2m")
            
            # Validate data and use fallbacks if needed
            if temperature is None:
                temperature = self.historical_averages["temperature"]
            if wind_speed is None:
                wind_speed = self.historical_averages["wind_speed"]
            if humidity is None:
                humidity = self.historical_averages["humidity"]
            
            # Determine if it's raining (precipitation > 0)
            is_raining = precipitation > 0
            
            return {
                "is_raining": is_raining,
                "temperature": round(float(temperature), 1),
                "wind_speed": round(float(wind_speed), 1),
                "humidity": round(float(humidity), 1),
                "precipitation": round(float(precipitation), 2),
                "data_source": "live_api",
                "timestamp": datetime.now().isoformat()
            }
            
        except requests.exceptions.RequestException as e:
            print(f"API request failed: {e}")
            return None
        except (KeyError, ValueError, TypeError) as e:
            print(f"Data parsing failed: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error in weather fetch: {e}")
            return None
    
    def _get_historical_fallback(self) -> Dict:
        """
        Generate weather data based on historical averages and seasonality
        Uses deterministic seasonal data when API is unavailable
        """
        current_month = datetime.now().month
        current_hour = datetime.now().hour
        
        # Seasonal temperature adjustments based on Bengaluru climate data
        if current_month in self.seasonal_adjustments["winter_months"]:
            # December, January, February - cooler mornings/evenings
            if 6 <= current_hour < 9 or 18 <= current_hour < 22:
                temp_base = 18.0
            else:
                temp_base = 24.0
            rain_chance = False  # Very low rain in winter
            humidity_base = 55
        elif current_month in self.seasonal_adjustments["summer_months"]:
            # March, April, May - hot and dry
            if 11 <= current_hour < 16:
                temp_base = 34.0  # Peak afternoon heat
            else:
                temp_base = 28.0
            rain_chance = False  # Pre-monsoon occasional showers
            humidity_base = 45
        elif current_month in self.seasonal_adjustments["monsoon_months"]:
            # June, July, August, September - monsoon season
            temp_base = 24.0
            # Higher chance of rain during monsoon, especially afternoon
            rain_chance = 14 <= current_hour < 20  # Afternoon/evening rain typical
            humidity_base = 80
        else:
            # October, November - post-monsoon
            temp_base = 25.0
            rain_chance = current_month == 10  # October can have rain
            humidity_base = 65
        
        # Time-of-day temperature adjustments (deterministic)
        if 5 <= current_hour < 7:
            temp_adjustment = -4  # Early morning cool
        elif 7 <= current_hour < 10:
            temp_adjustment = -2  # Morning
        elif 10 <= current_hour < 14:
            temp_adjustment = 2   # Late morning/early afternoon warm
        elif 14 <= current_hour < 17:
            temp_adjustment = 3   # Afternoon peak
        elif 17 <= current_hour < 20:
            temp_adjustment = 0   # Evening
        else:
            temp_adjustment = -3  # Night cool
        
        temperature = temp_base + temp_adjustment
        
        # Wind speed based on time (afternoon typically windier)
        if 14 <= current_hour < 18:
            wind_speed = 12.0
        else:
            wind_speed = 6.0
        
        # Humidity adjustments
        humidity = humidity_base
        if rain_chance:
            humidity = min(95, humidity + 15)
            temperature -= 3  # Rain cools things down
            wind_speed += 5   # More wind during rain
        
        # Ensure realistic bounds
        temperature = max(15, min(38, temperature))
        wind_speed = max(0, min(25, wind_speed))
        humidity = max(30, min(95, humidity))
        
        return {
            "is_raining": rain_chance,
            "temperature": round(temperature, 1),
            "wind_speed": round(wind_speed, 1),
            "humidity": round(humidity, 1),
            "precipitation": 2.5 if rain_chance else 0.0,
            "data_source": "historical_fallback",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_traffic_weather_correlation(self) -> Dict:
        """
        Calculate traffic impact based on weather conditions
        """
        weather = self.get_bengaluru_weather()
        
        # Base traffic multiplier
        traffic_multiplier = 1.0
        alerts = []
        
        # Rain impact (Bengaluru Gridlock Law)
        if weather["is_raining"]:
            if weather["precipitation"] > 2.0:
                traffic_multiplier *= 2.5  # Heavy rain
                alerts.append("🌧️ Heavy rain detected! Bengaluru Gridlock Law activated - 2.5x travel time")
            else:
                traffic_multiplier *= 1.8  # Light rain
                alerts.append("🌦️ Light rain - Traffic moves like government approvals")
        
        # Wind impact (Tree fall alert)
        if weather["wind_speed"] > 15:
            traffic_multiplier *= 1.3
            alerts.append("💨 High winds detected! Tree fall alert for Indiranagar/Jayanagar routes")
        
        # Temperature impact
        if weather["temperature"] > 32:
            traffic_multiplier *= 1.2
            alerts.append("🔥 Extreme heat - AC failures expected, tempers will flare")
        elif weather["temperature"] < 18:
            traffic_multiplier *= 1.1
            alerts.append("🥶 Unusual cold - Bengaluru drivers confused, drive extra slow")
        
        return {
            "weather_data": weather,
            "traffic_multiplier": round(traffic_multiplier, 2),
            "alerts": alerts,
            "risk_level": self._calculate_weather_risk_level(traffic_multiplier)
        }
    
    def _calculate_weather_risk_level(self, multiplier: float) -> str:
        """
        Calculate weather-based risk level
        """
        if multiplier >= 2.5:
            return "EXTREME"
        elif multiplier >= 2.0:
            return "HIGH"
        elif multiplier >= 1.5:
            return "MODERATE"
        else:
            return "LOW"
    
    def get_environmental_insights(self) -> Dict:
        """
        Get environmental insights and recommendations
        """
        weather = self.get_bengaluru_weather()
        insights = []
        recommendations = []
        
        # Rain insights
        if weather["is_raining"]:
            insights.append("Rain detected - Bengaluru transforms into Venice (but with more potholes)")
            recommendations.append("Carry umbrella, extra phone battery, and infinite patience")
        
        # Wind insights
        if weather["wind_speed"] > 15:
            insights.append("High winds - Trees plotting their revenge on power lines")
            recommendations.append("Avoid routes through Cubbon Park and Lalbagh")
        
        # Temperature insights
        if weather["temperature"] > 30:
            insights.append("Hot weather - AC bills will compete with rent")
            recommendations.append("Hydrate like you're crossing a desert")
        elif weather["temperature"] < 20:
            insights.append("Cool weather - Rare Bengaluru phenomenon detected")
            recommendations.append("Enjoy this gift from the weather gods")
        
        # Humidity insights
        if weather["humidity"] > 80:
            insights.append("High humidity - Hair will have its own weather system")
            recommendations.append("Embrace the frizz, resistance is futile")
        
        return {
            "insights": insights,
            "recommendations": recommendations,
            "weather_summary": self._generate_weather_summary(weather)
        }
    
    def _generate_weather_summary(self, weather: Dict) -> str:
        """
        Generate a witty weather summary
        """
        temp = weather["temperature"]
        
        if weather["is_raining"]:
            return f"🌧️ {temp}°C with rain - Perfect weather for Netflix and code reviews"
        elif temp > 30:
            return f"🔥 {temp}°C - Hotter than a production server during Black Friday"
        elif temp < 20:
            return f"❄️ {temp}°C - Cooler than a startup's burn rate projections"
        else:
            return f"🌤️ {temp}°C - Goldilocks weather, just right for outdoor coding"