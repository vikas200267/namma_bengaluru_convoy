"""
Silk Board Risk Calculator - Traffic Engine Module
Calculates frustration scores based on Bengaluru traffic conditions
Enhanced with proactive math-based logic and geospatial calculations
"""

import random
import datetime
from typing import Dict, Tuple, Optional
from haversine import haversine, Unit


class TripCalculator:
    """
    Handles trip calculations using geospatial math and fair fare logic
    """
    
    def __init__(self):
        # Bengaluru fare structure (based on auto-rickshaw rates)
        self.base_fare = 30.0  # First 2km
        self.rate_per_km = 15.0  # Rate after first 2km
        self.base_distance = 2.0  # Base distance in km
        
        # Known Bengaluru locations with coordinates
        self.bengaluru_locations = {
            "silk board": (12.9165, 77.6224),
            "electronic city": (12.8456, 77.6603),
            "koramangala": (12.9352, 77.6245),
            "whitefield": (12.9698, 77.7500),
            "marathahalli": (12.9591, 77.6974),
            "indiranagar": (12.9784, 77.6408),
            "mg road": (12.9716, 77.5946),
            "cubbon park": (12.9762, 77.5993),
            "jayanagar": (12.9237, 77.5838),
            "btm layout": (12.9165, 77.6101),
            "hsr layout": (12.9082, 77.6476),
            "banashankari": (12.9249, 77.5657),
            "rajajinagar": (12.9915, 77.5552),
            "malleshwaram": (13.0067, 77.5667),
            "yeshwantpur": (13.0284, 77.5546),
            "hebbal": (13.0358, 77.5970),
            "airport": (13.1986, 77.7066),
            "tin factory": (12.9165, 77.6224)  # Same as Silk Board area
        }
    
    def _calculate_real_surge_multiplier(self) -> float:
        """
        Calculate realistic surge multiplier based on actual time and day
        Uses real-world Bengaluru pricing patterns
        """
        import datetime
        now = datetime.datetime.now()
        hour = now.hour
        day = now.weekday()
        
        base_multiplier = 1.0
        
        # Peak evening hours (5 PM - 9 PM) - highest surge
        if 17 <= hour < 21:
            base_multiplier = 1.8 + (0.1 * (hour - 17))  # 1.8 to 2.2
        # Morning rush (8 AM - 10 AM)
        elif 8 <= hour < 10:
            base_multiplier = 1.5 + (0.1 * (hour - 8))  # 1.5 to 1.7
        # Late night (11 PM - 2 AM)
        elif hour >= 23 or hour < 2:
            base_multiplier = 1.6
        # Early morning (5 AM - 7 AM)
        elif 5 <= hour < 7:
            base_multiplier = 1.3
        # Off-peak hours
        else:
            base_multiplier = 1.1
        
        # Friday evening premium
        if day == 4 and 17 <= hour < 22:
            base_multiplier *= 1.2
        
        # Weekend late night premium
        if day in [4, 5] and (hour >= 22 or hour < 2):
            base_multiplier *= 1.15
        
        return round(base_multiplier, 2)
    
    def get_coordinates(self, location: str) -> Optional[Tuple[float, float]]:
        """
        Get coordinates for a known Bengaluru location
        """
        location_key = location.lower().strip()
        return self.bengaluru_locations.get(location_key)
    
    def calculate_distance(self, start_coords: Tuple[float, float], 
                          end_coords: Tuple[float, float]) -> float:
        """
        Calculate aerial distance using Haversine formula
        
        Args:
            start_coords: (latitude, longitude) of start point
            end_coords: (latitude, longitude) of end point
            
        Returns:
            Distance in kilometers
        """
        return haversine(start_coords, end_coords, unit=Unit.KILOMETERS)
    
    def calculate_fair_fare(self, start_location: str, end_location: str) -> Dict:
        """
        Calculate fair fare based on aerial distance using Haversine formula
        Uses real-time surge pricing based on current time
        
        Args:
            start_location: Starting location name
            end_location: Destination location name
            
        Returns:
            Dict with distance, fair_fare, and comparison data
        """
        # Get coordinates
        start_coords = self.get_coordinates(start_location)
        end_coords = self.get_coordinates(end_location)
        
        if not start_coords or not end_coords:
            return {
                "error": f"Unknown location(s): {start_location} or {end_location}",
                "available_locations": list(self.bengaluru_locations.keys())
            }
        
        # Calculate aerial distance
        aerial_distance = self.calculate_distance(start_coords, end_coords)
        
        # Calculate fair fare
        if aerial_distance <= self.base_distance:
            fair_fare = self.base_fare
        else:
            extra_distance = aerial_distance - self.base_distance
            fair_fare = self.base_fare + (extra_distance * self.rate_per_km)
        
        # Calculate real-time surge fare based on current time
        surge_multiplier = self._calculate_real_surge_multiplier()
        surge_fare = fair_fare * surge_multiplier
        
        # Calculate scam percentage
        scam_percentage = ((surge_fare - fair_fare) / fair_fare) * 100
        
        # Generate proactive message
        if scam_percentage > 50:
            message = f"🚨 SCAM ALERT! If auto guy asks for ₹{surge_fare:.0f}, he's scamming you by {scam_percentage:.0f}%"
        elif scam_percentage > 25:
            message = f"⚠️ Overpriced! Fair price is ₹{fair_fare:.0f}, not ₹{surge_fare:.0f}"
        else:
            message = f"✅ Reasonable fare range: ₹{fair_fare:.0f} - ₹{surge_fare:.0f}"
        
        return {
            "start_location": start_location,
            "end_location": end_location,
            "aerial_distance_km": round(aerial_distance, 2),
            "fair_fare": round(fair_fare, 0),
            "surge_fare": round(surge_fare, 0),
            "surge_multiplier": surge_multiplier,
            "scam_percentage": round(scam_percentage, 1),
            "message": message,
            "coordinates": {
                "start": start_coords,
                "end": end_coords
            }
        }


class TrafficEngine:
    """
    Handles traffic risk calculations for Bengaluru routes
    Enhanced with proactive chaos prediction
    """
    
    def __init__(self):
        self.high_risk_areas = [
            "Silk Board", "Tin Factory", "Electronic City", 
            "Whitefield", "Marathahalli", "Koramangala"
        ]
        self.surge_hours = (17, 20)  # 5 PM to 8 PM
        self.trip_calculator = TripCalculator()
    
    def predict_commute_chaos(self, weather_data: Dict) -> Dict:
        """
        Predict commute chaos score based on weather and time conditions
        
        Args:
            weather_data: Weather data from live_data module
            
        Returns:
            Dict with chaos score (0-10) and proactive recommendations
        """
        current_time = datetime.datetime.now()
        chaos_score = 0
        factors = []
        
        # Base chaos from time of day
        hour = current_time.hour
        is_peak_hour = self.surge_hours[0] <= hour < self.surge_hours[1]
        is_morning_rush = 8 <= hour < 10
        is_weekend = current_time.weekday() >= 5
        
        # Weather impact
        is_raining = weather_data.get("is_raining", False)
        wind_speed = weather_data.get("wind_speed", 0)
        temperature = weather_data.get("temperature", 25)
        
        # CHAOS CALCULATION LOGIC
        
        # Rain impact (major chaos factor)
        if is_raining:
            precipitation = weather_data.get("precipitation", 1.0)
            if precipitation > 2.0:
                chaos_score += 4  # Heavy rain
                factors.append("Heavy rain detected - Bengaluru enters aquatic mode")
            else:
                chaos_score += 2  # Light rain
                factors.append("Light rain - Roads become slip-n-slides")
        
        # Peak hour impact
        if is_peak_hour:
            chaos_score += 3
            factors.append("Peak hour chaos - Everyone leaving office simultaneously")
        elif is_morning_rush:
            chaos_score += 2
            factors.append("Morning rush - Coffee-deprived drivers everywhere")
        
        # Weekend relief
        if is_weekend:
            chaos_score -= 2
            factors.append("Weekend vibes - Slightly less murderous traffic")
        
        # Wind impact (tree fall risk)
        if wind_speed > 15:
            chaos_score += 1
            factors.append("High winds - Trees plotting revenge on power lines")
        
        # Temperature extremes
        if temperature > 35:
            chaos_score += 1
            factors.append("Extreme heat - AC failures and road rage incoming")
        elif temperature < 15:
            chaos_score += 1
            factors.append("Unusual cold - Confused Bengaluru drivers drive extra slow")
        
        # Friday factor
        if current_time.weekday() == 4:  # Friday
            chaos_score += 1
            factors.append("Friday effect - Weekend exodus begins")
        
        # Cap chaos score at 10
        chaos_score = min(max(chaos_score, 0), 10)
        
        # Generate proactive recommendations
        recommendation = self._generate_chaos_recommendation(chaos_score, is_raining, is_peak_hour, is_weekend)
        
        return {
            "chaos_score": chaos_score,
            "chaos_level": self._get_chaos_level(chaos_score),
            "factors": factors,
            "recommendation": recommendation,
            "weather_impact": self._calculate_weather_multiplier(weather_data),
            "timestamp": current_time.isoformat()
        }
    
    def _generate_chaos_recommendation(self, chaos_score: int, is_raining: bool, 
                                     is_peak_hour: bool, is_weekend: bool) -> str:
        """
        Generate proactive recommendations based on chaos score
        """
        # Special case: Rain + Peak Hour = Maximum Chaos
        if is_raining and is_peak_hour:
            return "🚨 MAXIMUM CHAOS DETECTED! Do not leave home. Order food. Binge Netflix. Claim 'internet issues' for meetings."
        
        if chaos_score >= 8:
            return "🔥 EXTREME CHAOS! Work from home. If you must travel, pack survival kit and inform next of kin."
        elif chaos_score >= 6:
            return "⚠️ HIGH CHAOS! Leave 2 hours early. Carry power bank, snacks, and meditation app."
        elif chaos_score >= 4:
            return "😐 MODERATE CHAOS! Add 1 hour buffer. Traffic will test your patience and phone battery."
        elif chaos_score >= 2:
            return "🙂 LOW CHAOS! Normal Bengaluru madness. Only minor existential crisis expected."
        else:
            return "✅ SMOOTH SAILING! Rare phenomenon detected. Enjoy this gift from traffic gods."
    
    def _get_chaos_level(self, chaos_score: int) -> str:
        """
        Convert chaos score to descriptive level
        """
        if chaos_score >= 8:
            return "APOCALYPTIC"
        elif chaos_score >= 6:
            return "EXTREME"
        elif chaos_score >= 4:
            return "HIGH"
        elif chaos_score >= 2:
            return "MODERATE"
        else:
            return "LOW"
    
    def _calculate_weather_multiplier(self, weather_data: Dict) -> float:
        """
        Calculate weather-based travel time multiplier
        """
        multiplier = 1.0
        
        if weather_data.get("is_raining", False):
            precipitation = weather_data.get("precipitation", 1.0)
            if precipitation > 2.0:
                multiplier *= 2.5  # Heavy rain
            else:
                multiplier *= 1.8  # Light rain
        
        if weather_data.get("wind_speed", 0) > 15:
            multiplier *= 1.3  # High winds
        
        return round(multiplier, 2)
    
    def calculate_frustration(self, location: str, time_of_day: str = None, 
                            is_raining: bool = None) -> Dict:
        """
        Calculate frustration score based on location and conditions
        
        Args:
            location: Current location or route
            time_of_day: Time in HH:MM format or None for current time
            is_raining: Rain status or None for random simulation
            
        Returns:
            Dict with frustration score (0-100) and witty warning message
        """
        current_time = datetime.datetime.now()
        
        # Parse time if provided
        if time_of_day:
            try:
                hour, minute = map(int, time_of_day.split(':'))
                current_time = current_time.replace(hour=hour, minute=minute)
            except:
                pass
        
        # Use actual weather data instead of simulation
        # is_raining should come from weather_data parameter or live API
        if is_raining is None:
            # Get real weather data from API
            from src.live_data import LiveDataEngine
            live_engine = LiveDataEngine()
            weather = live_engine.get_bengaluru_weather()
            is_raining = weather.get("is_raining", False)
        
        # Base frustration score
        frustration_score = 20
        warning_messages = []
        
        # Rain + Friday = 100% Risk (Code Red)
        if is_raining and current_time.weekday() == 4:  # Friday
            return {
                "score": 100,
                "risk_level": "CODE RED",
                "message": "🚨 MACHA ALERT! Rain + Friday = Perfect Storm! Cancel all plans, order Swiggy, and binge Netflix. Your Ola/Uber will cost more than your rent!",
                "eta_multiplier": 3.0
            }
        
        # High-risk area penalties
        location_lower = location.lower()
        if any(area.lower() in location_lower for area in self.high_risk_areas):
            frustration_score += 45
            if "silk board" in location_lower:
                warning_messages.append("Silk Board detected! Add +45 mins to any ETA")
            elif "tin factory" in location_lower:
                warning_messages.append("Tin Factory route = Career suicide during peak hours")
            elif "electronic city" in location_lower:
                warning_messages.append("E-City traffic moves slower than government approvals")
        
        # Surge hour multiplier (5 PM - 8 PM)
        if self.surge_hours[0] <= current_time.hour < self.surge_hours[1]:
            frustration_score += 25
            warning_messages.append("Peak hour surge! Your wallet will cry harder than you")
        
        # Rain penalty (if not Friday)
        if is_raining:
            frustration_score += 20
            warning_messages.append("Rain detected! Bengaluru drivers forget how to drive")
        
        # Weekend bonus (slight relief)
        if current_time.weekday() >= 5:  # Saturday/Sunday
            frustration_score -= 10
            warning_messages.append("Weekend vibes! Traffic slightly less murderous")
        
        # Cap at 100
        frustration_score = min(frustration_score, 100)
        
        # Determine risk level and final message
        if frustration_score >= 80:
            risk_level = "EXTREME"
            final_message = f"🔥 {' | '.join(warning_messages)} | Suggestion: Work from home and claim 'internet issues'"
        elif frustration_score >= 60:
            risk_level = "HIGH"
            final_message = f"⚠️ {' | '.join(warning_messages)} | Pack snacks and charge your phone"
        elif frustration_score >= 40:
            risk_level = "MODERATE"
            final_message = f"😐 {' | '.join(warning_messages)} | Manageable chaos, typical Bengaluru day"
        else:
            risk_level = "LOW"
            smooth_msg = "Surprisingly smooth! Did you check if it is actually Bengaluru?"
            final_message = f"✅ {' | '.join(warning_messages) if warning_messages else smooth_msg}"
        
        return {
            "score": frustration_score,
            "risk_level": risk_level,
            "message": final_message,
            "eta_multiplier": 1.0 + (frustration_score / 100)
        }
    
    def check_rain_friday_combo(self, current_time: datetime.datetime = None) -> bool:
        """
        Check if it's raining on a Friday (100% risk scenario)
        Uses real weather data from API
        """
        if current_time is None:
            current_time = datetime.datetime.now()
        
        is_friday = current_time.weekday() == 4
        
        # Get real weather data instead of simulation
        from src.live_data import LiveDataEngine
        live_engine = LiveDataEngine()
        weather = live_engine.get_bengaluru_weather()
        is_raining = weather.get("is_raining", False)
        
        return is_friday and is_raining
    
    def calculate_surge_multiplier(self, current_time: datetime.datetime = None) -> float:
        """
        Calculate surge pricing multiplier based on actual time patterns
        Uses real Bengaluru pricing data patterns
        """
        if current_time is None:
            current_time = datetime.datetime.now()
        
        hour = current_time.hour
        day = current_time.weekday()
        
        # Real-world surge patterns for Bengaluru
        # Peak hours (5 PM - 8 PM) - highest demand
        if self.surge_hours[0] <= hour < self.surge_hours[1]:
            base_surge = 2.0 + (0.3 * (hour - 17))  # 2.0 to 2.9
        # Morning rush (8 AM - 10 AM)
        elif 8 <= hour < 10:
            base_surge = 1.5 + (0.2 * (hour - 8))  # 1.5 to 1.9
        # Late night (11 PM - 2 AM) - limited drivers
        elif hour >= 23 or hour < 2:
            base_surge = 1.8
        # Early morning (5 AM - 7 AM)
        elif 5 <= hour < 7:
            base_surge = 1.4
        # Off-peak
        else:
            base_surge = 1.1
        
        # Friday/Saturday night premium
        if day in [4, 5] and hour >= 20:
            base_surge *= 1.15
        
        # Sunday evening return traffic
        if day == 6 and 17 <= hour < 21:
            base_surge *= 1.1
        
        return round(base_surge, 2)
    
    def get_route_delay(self, route_points: list) -> int:
        """
        Calculate additional delay for specific route points
        Based on real Bengaluru traffic patterns
        """
        total_delay = 0
        current_hour = datetime.datetime.now().hour
        is_peak = 17 <= current_hour < 20 or 8 <= current_hour < 10
        
        for point in route_points:
            point_lower = point.lower()
            
            # Silk Board and Tin Factory - notorious bottlenecks
            if "silk board" in point_lower or "tin factory" in point_lower:
                base_delay = 45 if is_peak else 20
            # Other high-risk areas
            elif any(area.lower() in point_lower for area in self.high_risk_areas):
                base_delay = 25 if is_peak else 12
            # Normal areas
            else:
                base_delay = 10 if is_peak else 5
            
            total_delay += base_delay
        
        return total_delay
    
    def get_live_traffic_wisdom(self) -> str:
        """
        Get random traffic wisdom for Bengaluru
        """
        wisdom = [
            "In Bengaluru, 'just 5 minutes away' means anywhere between 5 minutes to 5 hours",
            "Traffic signals are more like suggestions here",
            "If Google Maps says 30 mins, multiply by 2 and add your age",
            "Silk Board is not a place, it's a state of mind",
            "Auto drivers have PhD in traffic psychology",
            "Rain in Bengaluru = City goes into hibernation mode"
        ]
        return random.choice(wisdom)