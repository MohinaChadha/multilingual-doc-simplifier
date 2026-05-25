"""Ollama-based text simplification engine.

Handles communication with local Ollama instance.
Used for simplifying complex text to elementary reading level.
"""

import requests
import json
from typing import Optional


class SimplificationEngine:
    """Wrapper for Ollama simplification API."""
    
    def __init__(self, ollama_host: str = "http://localhost:11434", model: str = "mistral"):
        """Initialize Ollama connection.
        
        Args:
            ollama_host: URL to Ollama server
            model: Model name to use (must be pulled already)
        """
        self.ollama_host = ollama_host
        self.model = model
    
    def simplify(self, text: str, reading_level: str = "elementary") -> Optional[str]:
        """Simplify text to target reading level.
        
        Args:
            text: Text to simplify
            reading_level: Target level (elementary, middle, high)
        
        Returns:
            Simplified text or None if error
        """
        
        prompt = self._build_prompt(text, reading_level)
        
        try:
            response = requests.post(
                f"{self.ollama_host}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.3,  # Lower temp = more consistent output
                    "top_p": 0.9
                },
                timeout=120
            )
            
            if response.status_code == 200:
                result = response.json().get("response", "").strip()
                return result
            else:
                print(f"Ollama error: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.ConnectionError:
            print(f"Cannot connect to Ollama at {self.ollama_host}")
            print("Make sure Ollama is running: ollama serve")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
    
    def _build_prompt(self, text: str, reading_level: str) -> str:
        """Build prompt for Ollama based on reading level.
        
        Args:
            text: Text to simplify
            reading_level: Target level
        
        Returns:
            Formatted prompt
        """
        
        if reading_level == "elementary":
            return f"""You are an expert at making complex text simple and easy to understand.

Simplify this text to elementary school level (8-10 year old can understand):
- Use SHORT sentences (max 10 words each)
- Use SIMPLE, common words
- Remove jargon and complex terms
- Keep all IMPORTANT information
- Use bullet points if helpful
- Return ONLY the simplified text, NO explanations

Text to simplify:
{text}

Simplified text:"""
        
        elif reading_level == "middle":
            return f"""Simplify this text to middle school level (12-14 year old):
- Use medium-length sentences
- Use clear, straightforward language
- Avoid jargon
- Keep important details
- Return ONLY simplified text

Text:
{text}

Simplified:"""
        
        else:  # high school or default
            return f"""Simplify this text:
- Use clear language
- Remove unnecessary complexity
- Keep all information
- Return ONLY simplified text

Text:
{text}

Simplified:"""
    
    def health_check(self) -> bool:
        """Check if Ollama server is available.
        
        Returns:
            True if server responds, False otherwise
        """
        try:
            response = requests.get(f"{self.ollama_host}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False


if __name__ == "__main__":
    # Test the engine
    engine = SimplificationEngine()
    
    print("Checking Ollama connection...")
    if not engine.health_check():
        print("❌ Ollama not running. Start with: ollama serve")
        exit(1)
    
    print("✅ Connected!\n")
    
    test_text = """The policyholder must provide written notification to the insurance provider 
    within thirty (30) calendar days of the occurrence of any event that may give rise to a claim 
    under this policy. Failure to provide timely notice may result in forfeiture of benefits."""
    
    print("Original text:")
    print(test_text)
    print("\nSimplifying...")
    
    simplified = engine.simplify(test_text, reading_level="elementary")
    
    if simplified:
        print("\nSimplified text:")
        print(simplified)
    else:
        print("Error simplifying text")
