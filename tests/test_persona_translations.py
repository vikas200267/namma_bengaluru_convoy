"""
Test script to verify persona-based translations
"""

from src.slang_translator import SlangTranslator

def test_persona_translations():
    """Test all three personas with common phrases"""
    translator = SlangTranslator()
    
    test_phrases = [
        "I will be late",
        "This is too expensive",
        "Where is the food?",
        "Great job"
    ]
    
    personas = ["freshie", "techie", "local"]
    
    print("=" * 80)
    print("PERSONA-BASED TRANSLATION TEST")
    print("=" * 80)
    
    for phrase in test_phrases:
        print(f"\n📝 Original: '{phrase}'")
        print("-" * 80)
        
        for persona in personas:
            translation = translator.translate_phrase(phrase, "general", persona)
            icon = "🆕" if persona == "freshie" else "💻" if persona == "techie" else "🏠"
            print(f"{icon} {persona.upper():8} → {translation}")
    
    # Test fallback responses
    print("\n" + "=" * 80)
    print("FALLBACK RESPONSE TEST (Unknown Phrases)")
    print("=" * 80)
    
    unknown_phrases = [
        "The quantum mechanics are fascinating",
        "I love astrophysics",
        "This is a completely random phrase"
    ]
    
    for phrase in unknown_phrases:
        print(f"\n📝 Original: '{phrase}'")
        print("-" * 80)
        
        for persona in personas:
            translation = translator.translate_phrase(phrase, "general", persona)
            icon = "🆕" if persona == "freshie" else "💻" if persona == "techie" else "🏠"
            print(f"{icon} {persona.upper():8} → {translation}")
    
    print("\n" + "=" * 80)
    print("✅ All tests completed!")
    print("=" * 80)

if __name__ == "__main__":
    test_persona_translations()
