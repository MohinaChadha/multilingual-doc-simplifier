"""LibreTranslate-based translation engine.

Handles communication with local LibreTranslate instance.
Supports Hindi, Marathi, Spanish.
"""

import requests
from typing import Optional


class TranslationEngine:
    """Wrapper for LibreTranslate translation API."""
    
    # Language code mappings
    LANGUAGES = {
        "hindi": "hi",
        "marathi": "mr",
        "spanish": "es",
        "hi": "hi",
        "mr": "mr",
        "es": "es"
    }
    
    def __init__(self, host: str = "http://localhost:5000"):
        """Initialize LibreTranslate connection.
        
        Args:
            host: URL to LibreTranslate server
        """
        self.host = host
    
    def translate(self, text: str, target_language: str, source_language: str = "en") -> Optional[str]:
        """Translate text to target language.
        
        Args:
            text: Text to translate
            target_language: Target language (hindi, marathi, spanish, or code)
            source_language: Source language code (default: en)
        
        Returns:
            Translated text or None if error
        """
        
        # Normalize language name
        target_code = self.LANGUAGES.get(target_language.lower(), target_language)
        
        try:
            response = requests.post(
                f"{self.host}/translate",
                json={
                    "q": text,
                    "source_language": source_language,
                    "target_language": target_code
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json().get("translatedText", "")
                return result
            else:
                print(f"Translation error: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.ConnectionError:
            print(f"Cannot connect to LibreTranslate at {self.host}")
            print("Make sure it's running: libretranslate --host 0.0.0.0 --port 5000")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
    
    def get_languages(self) -> Optional[dict]:
        """Get list of available languages.
        
        Returns:
            Dict of available languages or None if error
        """
        try:
            response = requests.get(f"{self.host}/languages", timeout=5)
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None
    
    def health_check(self) -> bool:
        """Check if LibreTranslate server is available.
        
        Returns:
            True if server responds, False otherwise
        """
        try:
            response = requests.get(f"{self.host}/frontend/settings", timeout=5)
            return response.status_code == 200
        except:
            return False


if __name__ == "__main__":
    # Test the engine
    engine = TranslationEngine()
    
    print("Checking LibreTranslate connection...")
    if not engine.health_check():
        print("❌ LibreTranslate not running.")
        print("Start with: libretranslate --host 0.0.0.0 --port 5000")
        exit(1)
    
    print("✅ Connected!\n")
    
    test_text = "You must tell the insurance company within 30 days. If you don't, you lose your benefits."
    
    print("Original (English):")
    print(test_text)
    
    for lang in ["hindi", "marathi", "spanish"]:
        print(f"\nTranslating to {lang.title()}...")
        translated = engine.translate(test_text, target_language=lang)
        if translated:
            print(f"{lang.title()}: {translated}")
        else:
            print(f"Error translating to {lang}")
