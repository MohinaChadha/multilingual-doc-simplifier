"""Test script for simplification engine.

Run this to verify Ollama is working correctly.
"""

from simplification_engine import SimplificationEngine


def test_simplification():
    """Test simplification with sample documents."""
    
    engine = SimplificationEngine()
    
    # Test 1: Health check
    print("=" * 60)
    print("TEST 1: Ollama Health Check")
    print("=" * 60)
    if engine.health_check():
        print("✅ Ollama is running and accessible\n")
    else:
        print("❌ Cannot connect to Ollama")
        print("Start Ollama with: ollama serve")
        return False
    
    # Test documents
    test_cases = [
        {
            "name": "Healthcare Form",
            "text": """The provider must verify patient eligibility through the insurance verification system 
            prior to rendering services. Documentation of verification attempts must be maintained in the patient's file."""
        },
        {
            "name": "Legal Notice",
            "text": """The aforementioned parties acknowledge and agree that this settlement agreement constitutes 
            a complete and final resolution of all disputes, claims, and counterclaims between them."""
        },
        {
            "name": "Benefits Letter",
            "text": """Your eligibility for benefits will terminate on the last day of the month in which your 
            income exceeds 200% of the federal poverty level. You will receive notice of termination at least 10 days prior."""
        },
        {
            "name": "Insurance Policy",
            "text": """The policyholder must provide written notification to the insurance provider within thirty (30) 
            calendar days of the occurrence of any event that may give rise to a claim under this policy."""
        }
    ]
    
    # Test 2: Run simplification
    print("=" * 60)
    print("TEST 2: Simplification Engine")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: {test_case['name']}")
        print("-" * 60)
        print("ORIGINAL:")
        print(test_case['text'])
        print()
        
        simplified = engine.simplify(test_case['text'], reading_level="elementary")
        
        if simplified:
            print("SIMPLIFIED:")
            print(simplified)
            
            # Calculate metrics
            original_length = len(test_case['text'])
            simplified_length = len(simplified)
            reduction = round((1 - simplified_length / original_length) * 100)
            
            print(f"\n📊 Metrics:")
            print(f"   Original: {original_length} chars")
            print(f"   Simplified: {simplified_length} chars")
            print(f"   Reduction: {reduction}%")
        else:
            print("❌ Simplification failed")
            return False
    
    print("\n" + "=" * 60)
    print("✅ All tests passed!")
    print("=" * 60)
    return True


if __name__ == "__main__":
    test_simplification()
