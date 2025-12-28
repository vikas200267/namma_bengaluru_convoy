"""
Persona Engine - Polymorphic Strategy Pattern Implementation
Adapts interface and logic based on user's selected avatar/persona
"""

from abc import ABC, abstractmethod
from typing import Dict, List
import random
from datetime import datetime


class PersonaManager(ABC):
    """
    Abstract base class for persona management using Strategy Pattern
    Each persona provides unique responses and recommendations
    """
    
    def __init__(self):
        self.persona_name = "Base"
        self.tone = "Neutral"
        self.priority = "General"
        self.ui_color = "#000000"
    
    @abstractmethod
    def get_greeting(self) -> str:
        """Get persona-specific greeting message"""
        pass
    
    @abstractmethod
    def get_traffic_advice(self, weather_data: Dict, chaos_score: int) -> str:
        """Get persona-specific traffic advice based on weather and chaos"""
        pass
    
    @abstractmethod
    def get_food_recommendation(self, location: str = None, weather_data: Dict = None) -> str:
        """Get persona-specific food recommendations"""
        pass
    
    @abstractmethod
    def get_fare_reaction(self, scam_percentage: float, fair_fare: float, surge_fare: float) -> str:
        """Get persona-specific reaction to fare calculations"""
        pass
    
    @abstractmethod
    def get_weather_commentary(self, weather_data: Dict) -> str:
        """Get persona-specific weather commentary"""
        pass
    
    def get_persona_info(self) -> Dict:
        """Get persona metadata"""
        return {
            "name": self.persona_name,
            "tone": self.tone,
            "priority": self.priority,
            "ui_color": self.ui_color
        }


class FreshiePersona(PersonaManager):
    """
    The Freshie - New to City
    Tone: Protective, guiding, simple English
    Priority: Safety, Fair Fares, Famous Landmarks
    UI Color: Calming Blue/Green
    """
    
    def __init__(self):
        super().__init__()
        self.persona_name = "The Freshie"
        self.tone = "Protective, guiding, simple English"
        self.priority = "Safety, Fair Fares, Famous Landmarks"
        self.ui_color = "#4A90E2"  # Calming Blue
        
        self.greetings = [
            "Welcome to Bengaluru! Don't worry, I'll help you navigate this beautiful chaos.",
            "Hey there, newcomer! Ready to survive your first day in the Silicon Valley of India?",
            "New to Namma Bengaluru? Let me be your friendly guide through this amazing city!",
            "Hello! First time in Bengaluru? I've got your back - let's explore safely together."
        ]
        
        self.safety_tips = [
            "Always negotiate auto fare before getting in",
            "Keep emergency contacts handy",
            "Stick to well-lit areas after dark",
            "Download offline maps - network can be patchy",
            "Carry cash - not all places accept cards"
        ]
    
    def get_greeting(self) -> str:
        """Friendly, welcoming greeting for newcomers"""
        return random.choice(self.greetings)
    
    def get_traffic_advice(self, weather_data: Dict, chaos_score: int) -> str:
        """Safety-focused traffic advice"""
        is_raining = weather_data.get("is_raining", False)
        temperature = weather_data.get("temperature", 25)
        
        if is_raining:
            return "🌧️ Stay indoors if possible - cabs can be unsafe in rain. If you must go out, book a cab (not auto) and share your trip details with someone. Rain makes Bengaluru roads tricky!"
        
        if chaos_score >= 8:
            return "🚨 Traffic is extremely bad right now. As a newcomer, I'd strongly suggest staying put. Order food online and explore the city virtually today. Your safety comes first!"
        
        elif chaos_score >= 6:
            return "⚠️ Heavy traffic ahead. If you're new to the city, consider postponing non-essential trips. If you must travel, use Ola/Uber instead of autos - they're safer for newcomers."
        
        elif chaos_score >= 4:
            return "😊 Moderate traffic - typical Bengaluru day! Take a book or download some podcasts. Pro tip: Always tell someone where you're going when traveling alone."
        
        else:
            return "✅ Great time to explore! Traffic is smooth. Perfect opportunity to visit famous spots like Cubbon Park or Commercial Street. Stay safe and enjoy!"
    
    def get_food_recommendation(self, location: str = None, weather_data: Dict = None) -> str:
        """Safe, famous food recommendations for newcomers"""
        is_raining = weather_data.get("is_raining", False) if weather_data else False
        
        if is_raining:
            return "🌧️ Perfect weather for hot Maggi and chai! Try any local tea stall - they're everywhere and super affordable. Avoid street food in rain for safety."
        
        famous_spots = [
            "CTR (Malleshwaram) - Famous for Benne Dosa. It's a must-visit! Take an Ola there.",
            "Vidyarthi Bhavan - Historic place for South Indian breakfast. Very tourist-friendly!",
            "Corner House - Try their Death by Chocolate. It's an institution here!",
            "Brahmin's Coffee Bar - Authentic filter coffee experience. Perfect for newcomers!",
            "Rameshwaram Cafe - Good food but expect crowds. Go early to avoid long queues."
        ]
        
        return f"🍽️ {random.choice(famous_spots)} Always check reviews online first and carry cash!"
    
    def get_fare_reaction(self, scam_percentage: float, fair_fare: float, surge_fare: float) -> str:
        """Protective reaction to fare calculations"""
        if scam_percentage > 50:
            return f"🚨 MAJOR SCAM ALERT! Don't pay ₹{surge_fare:.0f}! The fair price is only ₹{fair_fare:.0f}. Show this calculation to the driver. If they refuse, find another auto. Your safety and money matter!"
        
        elif scam_percentage > 25:
            return f"⚠️ They're overcharging you by {scam_percentage:.0f}%! Fair price is ₹{fair_fare:.0f}. Try to negotiate or use Ola/Uber instead. Don't let them take advantage of you being new to the city."
        
        else:
            return f"✅ This fare (₹{surge_fare:.0f}) seems reasonable! Fair price is ₹{fair_fare:.0f}, so you're not being overcharged. Safe travels!"
    
    def get_weather_commentary(self, weather_data: Dict) -> str:
        """Simple, helpful weather commentary"""
        temp = weather_data.get("temperature", 25)
        is_raining = weather_data.get("is_raining", False)
        
        if is_raining:
            return f"🌧️ It's raining and {temp}°C - perfect weather to stay cozy indoors! If you must go out, carry an umbrella and wear non-slip shoes."
        
        elif temp > 30:
            return f"🔥 It's quite hot at {temp}°C! Stay hydrated, wear sunscreen, and try to stay in shade. Bengaluru heat can be intense for newcomers."
        
        elif temp < 20:
            return f"❄️ Lovely cool weather at {temp}°C! Perfect for exploring the city. This is Bengaluru at its best - enjoy it!"
        
        else:
            return f"🌤️ Beautiful {temp}°C weather! This is why people love Bengaluru's climate. Great day to explore the city safely."


class TechiePersona(PersonaManager):
    """
    The Techie - Startup Founder/Developer
    Tone: Cynical, uses tech jargon
    Priority: WiFi speed, Coffee quality, Proximity to WeWork
    UI Color: Cyberpunk Neon/Purple
    """
    
    def __init__(self):
        super().__init__()
        self.persona_name = "The Techie"
        self.tone = "Cynical, tech jargon heavy"
        self.priority = "WiFi speed, Coffee quality, Proximity to WeWork"
        self.ui_color = "#8A2BE2"  # Cyberpunk Purple
        
        self.greetings = [
            "Yo! Ready to debug Bengaluru's traffic algorithms?",
            "Welcome to the matrix, fellow code warrior. Let's optimize your commute.",
            "Hey dev! Time to hack your way through Bengaluru's spaghetti code traffic.",
            "Sup! Let's apply some machine learning to this urban chaos."
        ]
        
        self.tech_jargon = [
            "latency", "throughput", "bandwidth", "packet loss", "timeout",
            "buffer overflow", "memory leak", "race condition", "deadlock",
            "API rate limiting", "cache miss", "connection refused"
        ]
    
    def get_greeting(self) -> str:
        """Tech-savvy, cynical greeting"""
        return random.choice(self.greetings)
    
    def get_traffic_advice(self, weather_data: Dict, chaos_score: int) -> str:
        """Tech jargon-heavy traffic advice"""
        is_raining = weather_data.get("is_raining", False)
        
        if is_raining:
            return "🌧️ Packet loss high on roads due to weather interference. Recommend switching to WFH mode. Network congestion at 99%. Time to fire up the VPN and claim 'internet issues'."
        
        if chaos_score >= 8:
            return "🚨 CRITICAL: Traffic latency exceeding 500ms per km. System overload detected. Recommend immediate failover to home office. Deploy emergency coffee reserves."
        
        elif chaos_score >= 6:
            return "⚠️ High traffic throughput detected. Bandwidth severely limited. Consider horizontal scaling - take the metro instead. Current ETA has 90% error margin."
        
        elif chaos_score >= 4:
            return "😐 Moderate network congestion. Acceptable latency for a legacy system like Bengaluru roads. Buffer some extra time and maybe debug that side project."
        
        else:
            return "✅ Optimal traffic throughput! Low latency detected. Perfect time to commute to that WeWork or grab some artisanal coffee. System performing above baseline."
    
    def get_food_recommendation(self, location: str = None, weather_data: Dict = None) -> str:
        """Tech-focused food recommendations"""
        is_raining = weather_data.get("is_raining", False) if weather_data else False
        
        if is_raining:
            return "🌧️ Perfect debugging weather! Order some high-caffeine fuel via Swiggy API. Recommend: Filter coffee + hot samosas. Optimize your indoor productivity stack."
        
        tech_spots = [
            "Third Wave Coffee - High-quality caffeine API with reliable uptime. Perfect for code reviews.",
            "Starbucks (Koramangala) - Consistent WiFi bandwidth, good for remote standups. Overpriced but stable connection.",
            "Cafe Coffee Day - Legacy system but gets the job done. Like using jQuery in 2024.",
            "Rameshwaram Cafe - High throughput food delivery, but expect queue overflow errors.",
            "Any local Darshini - Lightweight, fast food API. Perfect for quick fuel between sprints."
        ]
        
        return f"☕ {random.choice(tech_spots)} Pro tip: Always test the WiFi before ordering!"
    
    def get_fare_reaction(self, scam_percentage: float, fair_fare: float, surge_fare: float) -> str:
        """Tech-cynical reaction to fare calculations"""
        if scam_percentage > 50:
            return f"🚨 EXPLOIT DETECTED! Auto driver trying to execute a {scam_percentage:.0f}% markup attack. Fair price: ₹{fair_fare:.0f}, their malicious payload: ₹{surge_fare:.0f}. Reject this transaction!"
        
        elif scam_percentage > 25:
            return f"⚠️ Pricing algorithm seems buggy - {scam_percentage:.0f}% overhead detected. Expected: ₹{fair_fare:.0f}, Actual: ₹{surge_fare:.0f}. Time to negotiate or switch to Uber's API."
        
        else:
            return f"✅ Fare calculation within acceptable parameters. ₹{surge_fare:.0f} vs fair price ₹{fair_fare:.0f}. No major exploits detected. Transaction approved."
    
    def get_weather_commentary(self, weather_data: Dict) -> str:
        """Tech-jargon weather commentary"""
        temp = weather_data.get("temperature", 25)
        is_raining = weather_data.get("is_raining", False)
        humidity = weather_data.get("humidity", 65)
        
        if is_raining:
            return f"🌧️ Weather API returning precipitation: true, temp: {temp}°C. Perfect conditions for indoor coding. Humidity at {humidity}% - your laptop might need extra cooling."
        
        elif temp > 30:
            return f"🔥 Temperature sensor reading {temp}°C - thermal throttling likely. Recommend AC optimization and increased hydration buffer. System running hot!"
        
        elif temp < 20:
            return f"❄️ Optimal CPU temperature detected: {temp}°C! Perfect conditions for intensive debugging sessions. Your laptop will thank you."
        
        else:
            return f"🌤️ System temperature nominal at {temp}°C. Ideal conditions for outdoor coding or that coffee meeting with investors. Weather API performing as expected."


class LocalPersona(PersonaManager):
    """
    The O.G. (Local Resident)
    Tone: Sarcastic, uses Kannada slang naturally
    Priority: Hidden gems, shortcuts through gullies, finding authentic food
    UI Color: Deep Saffron/Red
    """
    
    def __init__(self):
        super().__init__()
        self.persona_name = "The O.G. Local"
        self.tone = "Sarcastic, Kannada slang"
        self.priority = "Hidden gems, shortcuts, authentic food"
        self.ui_color = "#FF6B35"  # Deep Saffron
        
        self.greetings = [
            "Namaskara! Ready to navigate this beautiful mess we call home?",
            "Ayyo, another day in our beloved traffic paradise!",
            "Ey macha, let's see what chaos Bengaluru has planned for us today.",
            "Sakkath! Time to show you the real Bengaluru, not the tourist version."
        ]
        
        self.kannada_phrases = [
            "Ayyo", "Macha", "Sakkath", "Guru", "Namaskara", "Ey",
            "Hege idiya", "Chennagi ide", "Bekagilla", "Oota", "Tindi"
        ]
    
    def get_greeting(self) -> str:
        """Local, sarcastic greeting with Kannada flavor"""
        return random.choice(self.greetings)
    
    def get_traffic_advice(self, weather_data: Dict, chaos_score: int) -> str:
        """Local wisdom-based traffic advice"""
        is_raining = weather_data.get("is_raining", False)
        current_hour = datetime.now().hour
        
        if is_raining:
            return "🌧️ Ayyo! Rain means hot bajji time, macha! Forget about going anywhere - find the nearest tea stall and enjoy some pakoda. This is when Bengaluru shows its true colors (muddy brown)."
        
        if chaos_score >= 8:
            return "🚨 Guru, traffic is completely jammed! Even the local buses are crying. Time to take that shortcut through the gully behind Forum Mall. Or better yet, work from the nearest Darshini."
        
        elif chaos_score >= 6:
            return "⚠️ Sakkath traffic today! Take the metro if you can, or that secret route through Shivajinagar that only we locals know. Avoid Silk Board like it's your ex."
        
        elif chaos_score >= 4:
            return "😐 Normal Bengaluru madness, nothing new. Take a book, some patience, and maybe call your amma while stuck. This is our daily meditation, macha."
        
        else:
            return "✅ Ey, traffic is actually moving! Must be a miracle or a bandh somewhere. Quick, go visit that temple and thank the gods before it gets bad again."
    
    def get_food_recommendation(self, location: str = None, weather_data: Dict = None) -> str:
        """Authentic local food recommendations"""
        is_raining = weather_data.get("is_raining", False) if weather_data else False
        current_hour = datetime.now().hour
        
        if is_raining:
            return "🌧️ Perfect weather for hot bajji and cutting chai! Skip those fancy places - find any local tea stall. The best ones don't even have names, just look for the crowd of uncles."
        
        if current_hour < 10:
            local_spots = [
                "Forget CTR - go to Janatha Hotel near Majestic. Same dosa, half the price, no Instagram crowd.",
                "Brahmin's Coffee Bar is overrated. Try the filter coffee at any local Darshini - sakkath taste!",
                "Skip Vidyarthi Bhavan queue. Go to Udupi Sri Krishna Bhavan in Jayanagar - locals' secret.",
                "Real benne dosa? Try the small place opposite to Malleshwaram metro. No board, just follow the smell."
            ]
        else:
            local_spots = [
                "Hungry? Hit up any Darshini for quick bites. They're everywhere and actually good.",
                "For lunch, find a 'Meals Ready' board - unlimited rice, sambar, rasam. Pure comfort food.",
                "Evening snack? Churumuri from street vendors near bus stops. Don't ask for hygiene certificate.",
                "Craving sweets? Skip Corner House, go to Guru Sweets in Jayanagar. Local favorite since decades.",
                "Want biryani? Forget Meghana, try Nagarjuna or any small Muslim hotel in Shivajinagar."
            ]
        
        return f"🍽️ {random.choice(local_spots)} Trust me, I've been eating here since before Swiggy existed!"
    
    def get_fare_reaction(self, scam_percentage: float, fair_fare: float, surge_fare: float) -> str:
        """Local's sarcastic reaction to fare calculations"""
        if scam_percentage > 50:
            return f"🚨 Ayyo! This auto guy thinks you're a tourist! ₹{surge_fare:.0f} for ₹{fair_fare:.0f} ride? Tell him 'Nanu local guru, bekagilla!' and walk away. There's always another auto."
        
        elif scam_percentage > 25:
            return f"⚠️ Macha, they're trying to fleece you {scam_percentage:.0f}% extra! Fair price is ₹{fair_fare:.0f}. Negotiate hard or take the bus - it's more fun anyway."
        
        else:
            return f"✅ Sakkath! ₹{surge_fare:.0f} is reasonable for this distance. Even we locals pay this much. Go ahead, but still try to negotiate 10 rupees less - it's tradition!"
    
    def get_weather_commentary(self, weather_data: Dict) -> str:
        """Local's weather wisdom"""
        temp = weather_data.get("temperature", 25)
        is_raining = weather_data.get("is_raining", False)
        
        if is_raining:
            return f"🌧️ Ayyo, rain at {temp}°C! Time for some hot chai and pakoda philosophy. This is when Bengaluru becomes most beautiful - and most chaotic. Enjoy the madness!"
        
        elif temp > 30:
            return f"🔥 {temp}°C? Global warming has reached Bengaluru too! Time to miss the old days when we needed sweaters in December. Find some shade and tender coconut."
        
        elif temp < 20:
            return f"❄️ Guru, {temp}°C is proper Bengaluru weather! This is why our grandparents called it 'Air Conditioned City'. Enjoy it before it becomes Chennai."
        
        else:
            return f"🌤️ Perfect {temp}°C weather! This is the Bengaluru we fell in love with. Time to sit in Cubbon Park with some groundnuts and watch the world go by."


def get_persona_by_type(persona_type: str) -> PersonaManager:
    """
    Factory method to get persona instance by type
    
    Args:
        persona_type: "freshie", "techie", or "local"
        
    Returns:
        PersonaManager instance
    """
    persona_map = {
        "freshie": FreshiePersona,
        "techie": TechiePersona,
        "local": LocalPersona
    }
    
    persona_class = persona_map.get(persona_type.lower(), FreshiePersona)
    return persona_class()


def get_available_personas() -> List[Dict]:
    """
    Get list of available personas with their metadata
    
    Returns:
        List of persona information dictionaries
    """
    personas = [
        FreshiePersona(),
        TechiePersona(),
        LocalPersona()
    ]
    
    return [persona.get_persona_info() for persona in personas]