"""
Simple test script to validate NBSG modules
Run this to check if all modules are working correctly
"""

import sys
import os
import traceback
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_imports():
    """Test if all modules can be imported successfully"""
    print("🧪 Testing module imports...")
    
    try:
        from src.live_data import LiveDataEngine
        print("✅ LiveDataEngine imported successfully")
    except Exception as e:
        print(f"❌ LiveDataEngine import failed: {e}")
        return False
    
    try:
        from src.traffic_engine import TrafficEngine, TripCalculator
        print("✅ TrafficEngine and TripCalculator imported successfully")
    except Exception as e:
        print(f"❌ TrafficEngine import failed: {e}")
        return False
    
    try:
        from src.slang_translator import SlangTranslator
        print("✅ SlangTranslator imported successfully")
    except Exception as e:
        print(f"❌ SlangTranslator import failed: {e}")
        return False
    
    return True

def test_live_data():
    """Test LiveDataEngine functionality"""
    print("\n🌦️ Testing LiveDataEngine...")
    
    try:
        from src.live_data import LiveDataEngine
        engine = LiveDataEngine()
        weather_data = engine.get_bengaluru_weather()
        
        required_keys = ["is_raining", "temperature", "wind_speed", "humidity", "data_source"]
        for key in required_keys:
            if key not in weather_data:
                print(f"❌ Missing key in weather data: {key}")
                return False
        
        print(f"✅ Weather data retrieved: {weather_data['temperature']}°C, Rain: {weather_data['is_raining']}")
        print(f"   Data source: {weather_data['data_source']}")
        
        # Test traffic correlation
        correlation = engine.get_traffic_weather_correlation()
        print(f"✅ Traffic correlation calculated: {correlation['traffic_multiplier']}x multiplier")
        
        return True
    except Exception as e:
        print(f"❌ LiveDataEngine test failed: {e}")
        traceback.print_exc()
        return False

def test_traffic_engine():
    """Test TrafficEngine functionality"""
    print("\n🚦 Testing TrafficEngine...")
    
    try:
        from src.traffic_engine import TrafficEngine, TripCalculator
        engine = TrafficEngine()
        
        # Test chaos prediction
        sample_weather = {
            "is_raining": True,
            "temperature": 25.0,
            "wind_speed": 10.0,
            "precipitation": 2.0
        }
        
        chaos_data = engine.predict_commute_chaos(sample_weather)
        print(f"✅ Chaos prediction: Score {chaos_data['chaos_score']}/10, Level: {chaos_data['chaos_level']}")
        
        # Test trip calculator
        trip_calc = TripCalculator()
        fare_data = trip_calc.calculate_fair_fare("mg road", "electronic city")
        
        if "error" not in fare_data:
            print(f"✅ Fare calculation: ₹{fare_data['fair_fare']} for {fare_data['aerial_distance_km']}km")
            print(f"   Surge multiplier: {fare_data['surge_multiplier']}x (real-time based)")
        else:
            print(f"⚠️ Fare calculation returned error: {fare_data['error']}")
        
        return True
    except Exception as e:
        print(f"❌ TrafficEngine test failed: {e}")
        traceback.print_exc()
        return False

def test_slang_translator():
    """Test SlangTranslator functionality"""
    print("\n💬 Testing SlangTranslator...")
    
    try:
        from src.slang_translator import SlangTranslator
        translator = SlangTranslator()
        
        # Test basic translation
        translated = translator.translate_phrase("I will be late", "traffic", "local")
        print(f"✅ Translation: 'I will be late' → '{translated}'")
        
        # Test corporate to slang
        corporate_slang = translator.corporate_to_slang("great job")
        print(f"✅ Corporate translation: 'great job' → '{corporate_slang}'")
        
        # Test wisdom
        wisdom = translator.get_random_bengaluru_wisdom()
        print(f"✅ Bengaluru wisdom: {wisdom}")
        
        return True
    except Exception as e:
        print(f"❌ SlangTranslator test failed: {e}")
        traceback.print_exc()
        return False

def test_persona_engine():
    """Test PersonaEngine functionality"""
    print("\n🎭 Testing PersonaEngine...")
    
    try:
        from src.persona import get_persona_by_type, get_available_personas
        
        # Test persona factory
        freshie = get_persona_by_type("freshie")
        techie = get_persona_by_type("techie")
        local = get_persona_by_type("local")
        
        print(f"✅ Personas created: {freshie.persona_name}, {techie.persona_name}, {local.persona_name}")
        
        # Test greetings
        freshie_greeting = freshie.get_greeting()
        techie_greeting = techie.get_greeting()
        local_greeting = local.get_greeting()
        
        print(f"✅ Greetings generated successfully")
        
        # Test weather advice
        sample_weather = {
            "is_raining": True,
            "temperature": 25.0,
            "wind_speed": 10.0,
            "precipitation": 2.0
        }
        
        freshie_advice = freshie.get_traffic_advice(sample_weather, 6)
        techie_advice = techie.get_traffic_advice(sample_weather, 6)
        local_advice = local.get_traffic_advice(sample_weather, 6)
        
        print(f"✅ Traffic advice generated for all personas")
        
        # Test food recommendations
        freshie_food = freshie.get_food_recommendation(weather_data=sample_weather)
        techie_food = techie.get_food_recommendation(weather_data=sample_weather)
        local_food = local.get_food_recommendation(weather_data=sample_weather)
        
        print(f"✅ Food recommendations generated for all personas")
        
        # Test available personas
        available = get_available_personas()
        print(f"✅ Available personas: {len(available)} personas found")
        
        return True
    except Exception as e:
        print(f"❌ PersonaEngine test failed: {e}")
        traceback.print_exc()
        return False

def test_vibe_radar():
    """Test VibeRadarEngine functionality"""
    print("\n📊 Testing VibeRadarEngine...")
    
    try:
        from src.vibe_radar import VibeRadarEngine
        
        vibe_engine = VibeRadarEngine()
        
        # Test metrics calculation
        sample_weather = {
            "is_raining": True,
            "temperature": 24.0,
            "wind_speed": 12.0,
            "precipitation": 3.5,
            "humidity": 85.0
        }
        
        metrics = vibe_engine.calculate_vibe_metrics(
            weather_data=sample_weather,
            location="silk board",
            chaos_score=8,
            persona_type="techie"
        )
        
        required_metrics = ["Traffic Stress", "Wallet Damage", "Food Joy", "Weather Chaos"]
        for metric in required_metrics:
            if metric not in metrics:
                print(f"❌ Missing metric: {metric}")
                return False
            if not (0 <= metrics[metric] <= 100):
                print(f"❌ Invalid metric value for {metric}: {metrics[metric]}")
                return False
        
        print(f"✅ Metrics calculated: Traffic={metrics['Traffic Stress']:.0f}, Wallet={metrics['Wallet Damage']:.0f}, Food={metrics['Food Joy']:.0f}, Weather={metrics['Weather Chaos']:.0f}")
        
        # Test radar chart creation
        chart = vibe_engine.create_vibe_radar_chart(metrics, "techie", "Test Radar")
        print("✅ Radar chart created successfully")
        
        # Test interpretation
        interpretation = vibe_engine.get_vibe_interpretation(metrics, "techie")
        print(f"✅ Interpretation generated: {len(interpretation)} characters")
        
        return True
    except Exception as e:
        print(f"❌ VibeRadarEngine test failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🚁 NBSG Module Testing Suite")
    print("=" * 50)
    
    tests = [
        ("Module Imports", test_imports),
        ("Live Data Engine", test_live_data),
        ("Traffic Engine", test_traffic_engine),
        ("Slang Translator", test_slang_translator),
        ("Persona Engine", test_persona_engine),
        ("Vibe Radar Engine", test_vibe_radar)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name} test...")
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} test PASSED")
            else:
                print(f"❌ {test_name} test FAILED")
        except Exception as e:
            print(f"❌ {test_name} test CRASHED: {e}")
    
    print("\n" + "=" * 50)
    print(f"🎯 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! NBSG is ready for launch!")
        return True
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
