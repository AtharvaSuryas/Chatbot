#!/usr/bin/env python3
"""
Test script to verify deterministic behavior of the chatbot.
Same input should ALWAYS produce identical output.
"""

from main import get_response

def test_deterministic_behavior():
    """Test that the same input produces identical results every time."""

    test_input = "what are the timings"

    print("Testing Deterministic Behavior:")
    print("=" * 50)

    # Run the same query multiple times
    results = []
    for i in range(5):
        response, keyword, rule = get_response(test_input)
        results.append((response, keyword, rule))
        print(f"Run {i+1}: Response='{response}' | Keyword='{keyword}' | Rule='{rule}'")

    # Verify all results are identical
    first_result = results[0]
    all_identical = all(result == first_result for result in results)

    print("\n" + "=" * 50)
    if all_identical:
        print("✅ SUCCESS: All responses are identical - DETERMINISTIC BEHAVIOR CONFIRMED!")
        print(f"Consistent Result: {first_result}")
    else:
        print("❌ FAILURE: Responses vary - NON-DETERMINISTIC BEHAVIOR DETECTED!")
        for i, result in enumerate(results):
            print(f"  Run {i+1}: {result}")

if __name__ == "__main__":
    test_deterministic_behavior()