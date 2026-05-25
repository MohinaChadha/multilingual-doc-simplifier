"""Test script for translation engine.

Run this to verify LibreTranslate is working correctly.
"""

from translation_engine import TranslationEngine


def test_translation():
    """Test translation with sample documents."""
    
    engine = TranslationEngine()
    
    # Test 1: Health check
    print("=" * 60)
    print("TEST 1: LibreTranslate Health Check")
    print("=" * 60)
    if engine.health_check():
        print("✅ LibreTranslate is running and accessible\n")
    else:
        print("❌ Cannot connect to LibreTranslate")
        print("Start LibreTranslate with: libretranslate --host 0.0.0.0 --port 5000")
        return False
    
    # Test documents (already simplified)
    test_cases = [
        {
            "name": "Simple Healthcare",
            "text": "You must show your health card before the doctor sees you. Keep this paper in your medical folder."
        },
        {
            "name": "Simple Legal",
            "text": "Both people agree this is the final answer. No more fights about this."
        },
        {
            "name": "Simple Benefits",
            "text": "Your benefits stop when you earn too much money. We will tell you 10 days before it stops."
        }
    ]
    
    languages = ["hindi", "marathi", "spanish"]
    
    # Test 2: Run translations
    print("=" * 60)
    print("TEST 2: Translation Engine")
    print("=" * 60)
    
    for test_case in test_cases:
        print(f"\n📄 {test_case['name']}")
        print("ENGLISH:")
        print(test_case['text'])
        print()
        
        for lang in languages:
            translated = engine.translate(test_case['text'], target_language=lang)
            
            if translated:
                print(f"  🌍 {lang.upper()}: {translated}")
            else:
                print(f"  ❌ {lang.upper()}: Translation failed")
                return False
        
        print()
    
    print("=" * 60)
    print("✅ All translation tests passed!")
    print("=" * 60)
    return True


if __name__ == "__main__":
    test_translation()
