#!/usr/bin/env python3
"""
Test script to verify spelling normalization fixes.
Tests the specific misspelled keywords mentioned in requirements.
"""

from preprocessing import preprocess_text, normalize_spelling, normalize_synonyms
from main import get_response

def test_spelling_corrections():
    """Test that misspelled keywords are corrected and match rules properly."""

    print("Testing Spelling Normalization Fixes:")
    print("=" * 60)

    # Test cases for the specific misspellings mentioned in requirements
    test_cases = [
        ("timimgs", "timings", "What are the timimgs?"),  # timimgs -> timings
        ("institue", "institute", "Where is the institue?"),  # institue -> institute
        ("libary", "library", "libary timing"),  # libary -> library
        ("adress", "address", "What is the adress?"),  # adress -> address
        ("contct", "contact", "contct number"),  # contct -> contact
        ("scholership", "scholarship", "scholership details"),  # scholership -> scholarship
        ("plesement", "placement", "plesement assistance"),  # plesement -> placement
        ("admisson", "admissions", "admisson process"),  # admisson -> admissions
        ("corse", "course", "corse fees"),  # corse -> course
        ("progam", "program", "progam details"),  # progam -> program
        ("tution", "tuition", "tution cost"),  # tution -> tuition
        ("paymant", "payment", "paymant details"),  # paymant -> payment
        ("hostle", "hostel", "hostle facility"),  # hostle -> hostel
        ("accomodation", "accommodation", "accomodation available"),  # accomodation -> accommodation
        ("onine", "online", "onine classes"),  # onine -> online
        ("exm", "exam", "exm schedule"),  # exm -> exam
        ("schdule", "schedule", "schdule details"),  # schdule -> schedule
        ("websit", "website", "websit link"),  # websit -> website
    ]

    all_passed = True

    for misspelling, correction, test_query in test_cases:
        print(f"\nTesting: '{misspelling}' -> '{correction}'")
        print(f"Query: '{test_query}'")

        # Test preprocessing
        preprocessed = preprocess_text(test_query)
        print(f"Preprocessed: '{preprocessed}'")

        # Test spelling normalization directly
        tokens = [misspelling]
        normalized = normalize_spelling(tokens)
        print(f"Direct normalization: {tokens} -> {normalized}")

        # Test full response matching
        response, matched_keyword, rule_name = get_response(test_query)
        print(f"Response keyword: '{matched_keyword}'")
        print(f"Rule applied: '{rule_name}'")

        # Verify correction worked
        if correction in normalized:
            print("PASS: Spelling correction")
        else:
            print("FAIL: Spelling correction")
            all_passed = False

        # Verify rule matching works with corrected spelling
        if matched_keyword != "none":  # Not a fallback response
            print("PASS: Rule matching")
        else:
            print("FAIL: Rule matching")
            all_passed = False

        print("-" * 40)

    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 ALL SPELLING CORRECTIONS WORKING CORRECTLY!")
        print("✅ Misspelled keywords are properly normalized")
        print("✅ Normalized tokens are used for rule matching")
        print("✅ Rule-based matching works with corrected spellings")
    else:
        print("❌ SOME SPELLING CORRECTIONS FAILED")
        print("Please check the implementation")

    return all_passed

def test_synonym_normalization():
    """Test that synonym normalization maps related words to canonical keywords."""

    print("\nTesting Synonym Normalization:")
    print("=" * 60)

    # Test cases for synonym mapping
    synonym_test_cases = [
        ("tuition", "fees", "How much is tuition?"),
        ("cost", "fees", "What is the cost?"),
        ("payment", "fees", "How to make payment?"),
        ("phone", "contact_number", "Give me phone number"),
        ("mail", "email", "Send me an mail"),
        ("accommodation", "hostel", "Do you have accommodation?"),
        ("job", "placement", "Tell me about job placement"),
        ("financial_aid", "scholarships", "What financial_aid is available?"),
        ("online_learning", "online_classes", "Do you offer online_learning?"),
        ("test", "exam_schedule", "When is the test?"),
        ("site", "website", "Visit the site"),
    ]

    all_passed = True

    for synonym, canonical, test_query in synonym_test_cases:
        print(f"\nTesting synonym: '{synonym}' -> '{canonical}'")
        print(f"Query: '{test_query}'")

        # Test synonym normalization directly
        tokens = [synonym]
        normalized = normalize_synonyms(tokens)
        print(f"Direct synonym mapping: {tokens} -> {normalized}")

        # Test full preprocessing pipeline
        preprocessed = preprocess_text(test_query)
        print(f"Full preprocessing: '{preprocessed}'")

        # Test response matching
        response, matched_keyword, rule_name = get_response(test_query)
        print(f"Matched keyword: '{matched_keyword}'")
        print(f"Rule applied: '{rule_name}'")

        # Verify synonym mapping worked
        if canonical in normalized:
            print("PASS: Synonym mapping")
        else:
            print("FAIL: Synonym mapping")
            all_passed = False

        # Verify rule matching works with synonym
        if matched_keyword != "none":  # Not a fallback response
            print("PASS: Rule matching with synonym")
        else:
            print("FAIL: Rule matching with synonym")
            all_passed = False

        print("-" * 40)

    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 ALL SYNONYM MAPPINGS WORKING CORRECTLY!")
        print("✅ Synonyms are properly mapped to canonical keywords")
        print("✅ Mapped keywords are used for rule matching")
        print("✅ Rule-based matching works with synonyms")
    else:
        print("❌ SOME SYNONYM MAPPINGS FAILED")
        print("Please check the implementation")

    return all_passed

if __name__ == "__main__":
    spelling_ok = test_spelling_corrections()
    synonym_ok = test_synonym_normalization()

    print("\n" + "=" * 80)
    print("FINAL SUMMARY:")
    if spelling_ok and synonym_ok:
        print("🎉 ALL TESTS PASSED! Synonym-Aware FAQ Bot is fully implemented.")
    else:
        print("❌ SOME TESTS FAILED. Please check the implementation.")
    print("=" * 80)
