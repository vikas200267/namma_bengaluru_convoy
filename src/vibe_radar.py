"""
Vibe Radar - Dynamic Visualization Engine
Creates persona-aware radar charts showing Traffic Stress, Wallet Damage, Food Joy, Weather Chaos
"""

import plotly.graph_objects as go
import plotly.express as px
import numpy as np
from typing import Dict, List, Tuple
import random
from datetime import datetime


class VibeRadarEngine:
    """
    Generates dynamic radar charts based on weather, location, and persona
    """
    
    def __init__(self):
        self.metrics = [
            "Traffic Stress",
            "Wallet Damage", 
            "Food Joy",
            "Weather Chaos"
        ]
        
        # Base location stress multipliers
        self.location_stress = {
            "silk board": 0.9,
            "electronic city": 0.8,
            "whitefield": 0.7,
            "marathahalli": 0.8,
            "koramangala": 0.6,
            "indiranagar": 0.5,
            "mg road": 0.4,
            "cubbon park": 0.2,
            "jayanagar": 0.5,
            "btm layout": 0.6,
            "hsr layout": 0.5,
            "banashankari": 0.6,
            "malleshwaram": 0.4,
            "airport": 0.3,
            "tin factory": 0.9
        }
        
        # Food joy ratings by location
        self.location_food_joy = {
            "malleshwaram": 0.9,  # CTR and traditional spots
            "jayanagar": 0.8,     # Corner House, local eateries
            "koramangala": 0.7,   # Trendy cafes
            "indiranagar": 0.7,   # Pub street food
            "mg road": 0.6,       # Commercial area food
            "electronic city": 0.4, # Limited options
            "whitefield": 0.5,    # IT park food courts
            "silk board": 0.3,    # Traffic junction, limited food
            "cubbon park": 0.8,   # Street food around park
            "btm layout": 0.6,
            "hsr layout": 0.6,
            "banashankari": 0.7,
            "marathahalli": 0.5,
            "airport": 0.4,
            "tin factory": 0.3
        }
    
    def calculate_vibe_metrics(self, weather_data: Dict, location: str = None, 
                              chaos_score: int = 5, persona_type: str = "freshie") -> Dict:
        """
        Calculate the four vibe metrics based on current conditions
        
        Args:
            weather_data: Current weather conditions
            location: Current location (optional)
            chaos_score: Traffic chaos score (0-10)
            persona_type: Selected persona type
            
        Returns:
            Dict with metric values (0-100)
        """
        # Base calculations
        traffic_stress = self._calculate_traffic_stress(weather_data, location, chaos_score)
        wallet_damage = self._calculate_wallet_damage(weather_data, location, chaos_score)
        food_joy = self._calculate_food_joy(weather_data, location, persona_type)
        weather_chaos = self._calculate_weather_chaos(weather_data)
        
        # Persona adjustments
        traffic_stress, wallet_damage, food_joy, weather_chaos = self._apply_persona_adjustments(
            traffic_stress, wallet_damage, food_joy, weather_chaos, persona_type
        )
        
        return {
            "Traffic Stress": min(100, max(0, traffic_stress)),
            "Wallet Damage": min(100, max(0, wallet_damage)),
            "Food Joy": min(100, max(0, food_joy)),
            "Weather Chaos": min(100, max(0, weather_chaos))
        }
    
    def _calculate_traffic_stress(self, weather_data: Dict, location: str, chaos_score: int) -> float:
        """Calculate traffic stress metric"""
        base_stress = chaos_score * 10  # Convert 0-10 to 0-100
        
        # Weather impact
        if weather_data.get("is_raining", False):
            precipitation = weather_data.get("precipitation", 1.0)
            if precipitation > 2.0:
                base_stress = 100  # Max stress in heavy rain
            else:
                base_stress *= 1.5  # Moderate rain increase
        
        # Location impact
        if location:
            location_multiplier = self.location_stress.get(location.lower(), 0.5)
            base_stress *= (1 + location_multiplier)
        
        # Time of day impact
        current_hour = datetime.now().hour
        if 17 <= current_hour < 20:  # Peak hours
            base_stress *= 1.3
        elif 8 <= current_hour < 10:  # Morning rush
            base_stress *= 1.2
        
        # Weekend relief
        if datetime.now().weekday() >= 5:
            base_stress *= 0.8
        
        return base_stress
    
    def _calculate_wallet_damage(self, weather_data: Dict, location: str, chaos_score: int) -> float:
        """Calculate wallet damage metric"""
        base_damage = 30  # Base wallet damage
        
        # Traffic-based surge pricing
        base_damage += chaos_score * 5
        
        # Weather surge
        if weather_data.get("is_raining", False):
            base_damage += 25  # Rain surge
        
        # Location-based pricing
        if location:
            expensive_areas = ["airport", "whitefield", "electronic city", "koramangala"]
            if location.lower() in expensive_areas:
                base_damage += 20
            
            cheap_areas = ["jayanagar", "malleshwaram", "banashankari"]
            if location.lower() in cheap_areas:
                base_damage -= 10
        
        # Peak hour surge
        current_hour = datetime.now().hour
        if 17 <= current_hour < 20 or 8 <= current_hour < 10:
            base_damage += 15
        
        # Friday surge
        if datetime.now().weekday() == 4:
            base_damage += 10
        
        return base_damage
    
    def _calculate_food_joy(self, weather_data: Dict, location: str, persona_type: str) -> float:
        """Calculate food joy metric"""
        base_joy = 50  # Neutral food joy
        
        # Location-based food quality
        if location:
            location_joy = self.location_food_joy.get(location.lower(), 0.5)
            base_joy = location_joy * 100
        
        # Weather impact on food joy
        if weather_data.get("is_raining", False):
            base_joy += 20  # Rain = hot food joy
        
        temp = weather_data.get("temperature", 25)
        if temp > 30:
            base_joy += 10  # Hot weather = cold treats joy
        elif temp < 20:
            base_joy += 15  # Cool weather = hot food joy
        
        # Time-based adjustments
        current_hour = datetime.now().hour
        if 12 <= current_hour < 14:  # Lunch time
            base_joy += 15
        elif 16 <= current_hour < 18:  # Snack time
            base_joy += 10
        elif 19 <= current_hour < 21:  # Dinner time
            base_joy += 20
        
        return base_joy
    
    def _calculate_weather_chaos(self, weather_data: Dict) -> float:
        """Calculate weather chaos metric"""
        chaos = 0
        
        # Rain chaos
        if weather_data.get("is_raining", False):
            precipitation = weather_data.get("precipitation", 1.0)
            chaos += min(50, precipitation * 15)  # Max 50 from rain
        
        # Wind chaos
        wind_speed = weather_data.get("wind_speed", 0)
        if wind_speed > 15:
            chaos += min(30, (wind_speed - 15) * 2)  # Max 30 from wind
        
        # Temperature extremes
        temp = weather_data.get("temperature", 25)
        if temp > 35:
            chaos += min(25, (temp - 35) * 5)  # Hot weather chaos
        elif temp < 15:
            chaos += min(25, (15 - temp) * 5)  # Cold weather chaos
        
        # Humidity chaos
        humidity = weather_data.get("humidity", 65)
        if humidity > 85:
            chaos += min(15, (humidity - 85) * 1)  # High humidity chaos
        
        return chaos
    
    def _apply_persona_adjustments(self, traffic_stress: float, wallet_damage: float, 
                                 food_joy: float, weather_chaos: float, persona_type: str) -> Tuple[float, float, float, float]:
        """Apply persona-specific adjustments to metrics"""
        
        if persona_type == "freshie":
            # Freshies are more stressed by everything
            traffic_stress *= 1.2
            wallet_damage *= 1.3  # More concerned about money
            weather_chaos *= 1.1
            food_joy *= 0.9  # Less adventurous with food
            
        elif persona_type == "techie":
            # Techies are less stressed but more wallet-conscious
            traffic_stress *= 0.9  # Can work from anywhere
            wallet_damage *= 1.1  # Startup budget concerns
            food_joy *= 1.1  # Love good coffee and food
            weather_chaos *= 0.8  # Indoor lifestyle
            
        elif persona_type == "local":
            # Locals know how to handle everything
            traffic_stress *= 0.7  # Know all the shortcuts
            wallet_damage *= 0.8  # Know how to negotiate
            food_joy *= 1.3  # Know all the best spots
            weather_chaos *= 0.6  # Used to Bengaluru weather
        
        return traffic_stress, wallet_damage, food_joy, weather_chaos
    
    def create_vibe_radar_chart(self, metrics: Dict, persona_type: str = "freshie", 
                               title: str = "Bengaluru Vibe Radar") -> go.Figure:
        """
        Create a beautiful radar chart with enhanced glassmorphism styling and 3D effects
        
        Args:
            metrics: Dictionary with metric values
            persona_type: Selected persona for color theming
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        # Enhanced persona color schemes with gradients
        persona_colors = {
            "freshie": {
                "line": "#4A90E2",
                "fill": "rgba(74, 144, 226, 0.4)",
                "bg": "rgba(74, 144, 226, 0.1)",
                "glow": "rgba(74, 144, 226, 0.6)"
            },
            "techie": {
                "line": "#8A2BE2", 
                "fill": "rgba(138, 43, 226, 0.4)",
                "bg": "rgba(138, 43, 226, 0.1)",
                "glow": "rgba(138, 43, 226, 0.6)"
            },
            "local": {
                "line": "#FF6B35",
                "fill": "rgba(255, 107, 53, 0.4)", 
                "bg": "rgba(255, 107, 53, 0.1)",
                "glow": "rgba(255, 107, 53, 0.6)"
            }
        }
        
        colors = persona_colors.get(persona_type, persona_colors["freshie"])
        
        # Prepare data for radar chart
        categories = list(metrics.keys())
        values = list(metrics.values())
        
        # Close the radar chart by adding first value at the end
        categories_closed = categories + [categories[0]]
        values_closed = values + [values[0]]
        
        # Create the enhanced radar chart
        fig = go.Figure()
        
        # Add background circles for depth
        for i in range(5):
            opacity = 0.1 - (i * 0.02)
            fig.add_trace(go.Scatterpolar(
                r=[100] * len(categories_closed),
                theta=categories_closed,
                mode='lines',
                line=dict(color=colors["line"], width=1, dash='dot'),
                opacity=opacity,
                showlegend=False,
                hoverinfo='skip'
            ))
        
        # Main data trace with enhanced styling
        fig.add_trace(go.Scatterpolar(
            r=values_closed,
            theta=categories_closed,
            fill='toself',
            fillcolor=colors["fill"],
            line=dict(
                color=colors["line"], 
                width=4,
                shape='spline',
                smoothing=0.3
            ),
            marker=dict(
                color=colors["line"],
                size=12,
                line=dict(color='white', width=3),
                symbol='circle'
            ),
            name='Current Vibe',
            hovertemplate='<b>%{theta}</b><br>' +
                         'Level: %{r:.0f}/100<br>' +
                         '<extra></extra>',
            hoverlabel=dict(
                bgcolor=colors["bg"],
                bordercolor=colors["line"],
                font=dict(color='white', size=12)
            )
        ))
        
        # Add glow effect trace
        fig.add_trace(go.Scatterpolar(
            r=values_closed,
            theta=categories_closed,
            mode='lines',
            line=dict(
                color=colors["glow"],
                width=8
            ),
            opacity=0.3,
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Enhanced styling for glassmorphism effect
        fig.update_layout(
            polar=dict(
                bgcolor='rgba(0,0,0,0)',  # Transparent background
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    tickfont=dict(size=11, color='rgba(255,255,255,0.8)', family='Rajdhani'),
                    gridcolor='rgba(255,255,255,0.15)',
                    linecolor='rgba(255,255,255,0.2)',
                    tickmode='linear',
                    tick0=0,
                    dtick=20,
                    showticklabels=True,
                    ticksuffix='',
                    layer='below traces'
                ),
                angularaxis=dict(
                    tickfont=dict(size=13, color='rgba(255,255,255,0.95)', family='Rajdhani', weight='bold'),
                    gridcolor='rgba(255,255,255,0.2)',
                    linecolor='rgba(255,255,255,0.3)',
                    layer='below traces'
                )
            ),
            showlegend=False,
            title=dict(
                text=f"<b>{title}</b>",
                x=0.5,
                y=0.95,
                font=dict(size=18, color='rgba(255,255,255,0.95)', family='Orbitron', weight='bold'),
                xanchor='center'
            ),
            paper_bgcolor='rgba(0,0,0,0)',  # Transparent paper background
            plot_bgcolor='rgba(0,0,0,0)',   # Transparent plot background
            margin=dict(l=60, r=60, t=100, b=60),
            height=450,
            width=450,
            font=dict(family='Rajdhani')
        )
        
        # Add annotations for metric values
        for i, (category, value) in enumerate(metrics.items()):
            angle = i * (360 / len(metrics))
            color_intensity = "high" if value > 70 else "medium" if value > 40 else "low"
            
            if color_intensity == "high":
                annotation_color = "#ff4444"
                bg_color = "rgba(255, 68, 68, 0.2)"
            elif color_intensity == "medium":
                annotation_color = "#ffff44"
                bg_color = "rgba(255, 255, 68, 0.2)"
            else:
                annotation_color = "#44ff44"
                bg_color = "rgba(68, 255, 68, 0.2)"
            
            fig.add_annotation(
                x=0.5 + 0.35 * np.cos(np.radians(angle - 90)),
                y=0.5 + 0.35 * np.sin(np.radians(angle - 90)),
                text=f"<b>{value:.0f}</b>",
                showarrow=False,
                font=dict(size=14, color=annotation_color, family='Orbitron', weight='bold'),
                bgcolor=bg_color,
                bordercolor=annotation_color,
                borderwidth=1,
                borderpad=4,
                xref="paper",
                yref="paper"
            )
        
        return fig
    
    def get_vibe_interpretation(self, metrics: Dict, persona_type: str) -> str:
        """
        Get persona-specific interpretation of the vibe metrics
        
        Args:
            metrics: Current vibe metrics
            persona_type: Selected persona
            
        Returns:
            Interpretation string
        """
        interpretations = {
            "freshie": self._get_freshie_interpretation(metrics),
            "techie": self._get_techie_interpretation(metrics), 
            "local": self._get_local_interpretation(metrics)
        }
        
        return interpretations.get(persona_type, interpretations["freshie"])
    
    def _get_freshie_interpretation(self, metrics: Dict) -> str:
        """Freshie persona interpretation"""
        traffic = metrics["Traffic Stress"]
        wallet = metrics["Wallet Damage"]
        food = metrics["Food Joy"]
        weather = metrics["Weather Chaos"]
        
        if traffic > 80:
            return "🚨 High stress situation! Consider staying indoors and ordering food delivery. Your safety is most important."
        elif wallet > 70:
            return "💸 Expensive conditions detected! Budget carefully and try to negotiate fares. Look for cheaper alternatives."
        elif food > 70:
            return "🍽️ Great time to explore local food! Try some famous Bengaluru specialties, but stick to well-reviewed places."
        elif weather > 60:
            return "🌧️ Weather is challenging! Carry an umbrella, wear appropriate clothes, and be extra careful while traveling."
        else:
            return "✅ Conditions look manageable! Good time to explore the city safely. Enjoy your Bengaluru experience!"
    
    def _get_techie_interpretation(self, metrics: Dict) -> str:
        """Techie persona interpretation"""
        traffic = metrics["Traffic Stress"]
        wallet = metrics["Wallet Damage"]
        food = metrics["Food Joy"]
        weather = metrics["Weather Chaos"]
        
        if traffic > 80:
            return "🚨 System overload detected! Network latency critical. Recommend WFH mode and claim 'internet connectivity issues'."
        elif wallet > 70:
            return "💸 High burn rate alert! Optimize your spending algorithms. Consider switching to public transport APIs."
        elif food > 70:
            return "☕ Perfect conditions for food exploration! Time to discover that artisanal coffee spot or new co-working cafe."
        elif weather > 60:
            return "🌧️ Environmental variables unstable! Indoor coding session recommended. Perfect debugging weather."
        else:
            return "✅ All systems nominal! Good time for that coffee meeting with investors or team standup at a cafe."
    
    def _get_local_interpretation(self, metrics: Dict) -> str:
        """Local persona interpretation"""
        traffic = metrics["Traffic Stress"]
        wallet = metrics["Wallet Damage"]
        food = metrics["Food Joy"]
        weather = metrics["Weather Chaos"]
        
        if traffic > 80:
            return "🚨 Ayyo! Traffic is sakkath bad today! Time to take that secret gully route or just chill at home with some chai."
        elif wallet > 70:
            return "💸 Auto guys are being greedy today! Time to show your negotiation skills or take the bus like a true local."
        elif food > 70:
            return "🍽️ Perfect time for some authentic local food! Skip the fancy places - find that hidden gem only locals know about."
        elif weather > 60:
            return "🌧️ Typical Bengaluru weather drama! Time for hot bajji and cutting chai. This is when the city shows its true character."
        else:
            return "✅ Sakkath conditions today! Good time to explore those places tourists never find. Enjoy the real Bengaluru!"