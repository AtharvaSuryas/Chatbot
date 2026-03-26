"""
Text Preprocessing Module for Rule-Based Chatbot

This module provides text preprocessing functionality using only basic Python.
It implements a 6-step preprocessing pipeline that runs before keyword matching.

WHY TEXT PREPROCESSING IS IMPORTANT FOR RULE-BASED SYSTEMS:
==============================================================
• NORMALIZATION: Ensures consistent text processing across different inputs
• NOISE REDUCTION: Removes irrelevant elements (punctuation, stopwords)
• SPELLING CORRECTION: Handles common typos without complex libraries
• SYNONYM MAPPING: Maps related words to canonical keywords for better FAQ matching
• DETERMINISTIC: Same preprocessing always produces same output
• EFFICIENCY: Lightweight processing suitable for rule-based matching
==============================================================
"""

def preprocess_text(text: str) -> str:
    """
    Apply 6-step text preprocessing pipeline.

    Args:
        text: Raw input text string

    Returns:
        str: Preprocessed text ready for keyword matching
    """
    # Step 1: Convert to lowercase
    processed = text.lower()

    # Step 2: Remove punctuation
    processed = remove_punctuation(processed)

    # Step 3: Tokenize into words
    tokens = tokenize_words(processed)

    # Step 4: Remove stopwords
    tokens = remove_stopwords(tokens)

    # Step 5: Apply spelling normalization
    tokens = normalize_spelling(tokens)

    # Step 6: Apply synonym normalization
    tokens = normalize_synonyms(tokens)

    # Rejoin tokens back into a single string for keyword matching
    return ' '.join(tokens)


def remove_punctuation(text: str) -> str:
    """
    Remove common punctuation marks from text.

    Args:
        text: Input text string

    Returns:
        str: Text with punctuation removed
    """
    # Define punctuation characters to remove
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    # Remove each punctuation character
    for char in punctuation:
        text = text.replace(char, ' ')

    return text


def tokenize_words(text: str) -> list[str]:
    """
    Split text into individual words (tokens).

    Args:
        text: Input text string

    Returns:
        list[str]: List of word tokens
    """
    # Split on whitespace and filter out empty strings
    return [word for word in text.split() if word.strip()]


def remove_stopwords(tokens: list[str]) -> list[str]:
    """
    Remove common English stopwords from token list.

    Args:
        tokens: List of word tokens

    Returns:
        list[str]: Tokens with stopwords removed
    """
    # Common English stopwords (basic list, no external libraries)
    stopwords = {
        'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
        'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
        'to', 'was', 'will', 'with', 'would', 'i', 'you', 'me', 'my',
        'your', 'we', 'our', 'they', 'their', 'this', 'these', 'those',
        'am', 'do', 'does', 'did', 'have', 'had', 'can', 'could', 'should',
        'will', 'would', 'may', 'might', 'must', 'shall', 'what', 'when',
        'where', 'why', 'how', 'who', 'which', 'what', 'all', 'any',
        'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such',
        'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too',
        'very', 'just', 'but', 'about', 'into', 'through', 'during',
        'before', 'after', 'above', 'below', 'up', 'down', 'out', 'off',
        'over', 'under', 'again', 'further', 'then', 'once'
    }

    # Remove stopwords (case-insensitive)
    return [token for token in tokens if token.lower() not in stopwords]


def normalize_spelling(tokens: list[str]) -> list[str]:
    """
    Apply comprehensive spelling normalization using a predefined dictionary.

    This function corrects common misspellings of chatbot keywords to ensure
    consistent rule matching. Applied to EVERY token after tokenization.

    Args:
        tokens: List of word tokens

    Returns:
        list[str]: Tokens with common misspellings corrected
    """
    # Comprehensive spelling correction dictionary (focused on chatbot keywords)
    spelling_corrections = {
        # Timing-related keywords
        'timming': 'timing',
        'timimgs': 'timings',
        'timings': 'timings',
        'timimg': 'timing',
        'timng': 'timing',

        # Institute-related keywords
        'institue': 'institute',
        'instiute': 'institute',
        'institu': 'institute',
        'instut': 'institute',

        # Library-related keywords
        'libary': 'library',
        'libray': 'library',
        'librry': 'library',
        'libray': 'library',

        # Address-related keywords
        'adress': 'address',
        'addres': 'address',
        'addrss': 'address',
        'adrs': 'address',

        # Contact-related keywords
        'contct': 'contact',
        'contat': 'contact',
        'contct': 'contact',
        'conact': 'contact',

        # Phone-related keywords
        'phon': 'phone',
        'fone': 'phone',
        'fone': 'phone',
        'phne': 'phone',

        # Email-related keywords
        'emal': 'email',
        'mail': 'email',
        'emai': 'email',
        'eml': 'email',

        # Scholarship-related keywords
        'scholership': 'scholarship',
        'scholorship': 'scholarship',
        'scholship': 'scholarship',
        'scholarhip': 'scholarship',

        # Placement-related keywords
        'plesement': 'placement',
        'plesment': 'placement',
        'placemnt': 'placement',
        'placeent': 'placement',

        # Admission-related keywords
        'admission': 'admissions',
        'admisson': 'admissions',
        'admision': 'admissions',
        'admissns': 'admissions',

        # Course-related keywords
        'corse': 'course',
        'corses': 'courses',
        'courss': 'courses',
        'cors': 'course',

        # Subject-related keywords
        'subjct': 'subject',
        'subjet': 'subject',
        'subjec': 'subject',
        'subjt': 'subject',

        # Program-related keywords
        'progam': 'program',
        'progrm': 'program',
        'programe': 'program',
        'prgm': 'program',

        # Tuition-related keywords
        'tuition': 'tuition',
        'tution': 'tuition',
        'tuitn': 'tuition',
        'tuiton': 'tuition',

        # Payment-related keywords
        'paymant': 'payment',
        'paymet': 'payment',
        'paymnt': 'payment',
        'pymnt': 'payment',

        # Hostel-related keywords
        'hostel': 'hostel',
        'hostle': 'hostel',
        'hostl': 'hostel',
        'hosel': 'hostel',

        # Accommodation-related keywords
        'accomodation': 'accommodation',
        'accomodaton': 'accommodation',
        'accomodation': 'accommodation',
        'accomodaton': 'accommodation',

        # Online-related keywords
        'online': 'online',
        'onine': 'online',
        'onln': 'online',
        'onlin': 'online',

        # Exam-related keywords
        'exams': 'exam',
        'exm': 'exam',
        'exm': 'exam',
        'xam': 'exam',

        # Schedule-related keywords
        'schdule': 'schedule',
        'schedual': 'schedule',
        'schedual': 'schedule',
        'schdul': 'schedule',

        # Website-related keywords
        'website': 'website',
        'websit': 'website',
        'webite': 'website',
        'websit': 'website',

        # Fee-related keywords
        'fee': 'fees',
        'feee': 'fees',
        'fe': 'fees',

        # Cost-related keywords
        'cost': 'cost',
        'cst': 'cost',
        'costt': 'cost',

        # Application/apply-related keywords
        'aply': 'apply',
        'appli': 'apply',
        'appl': 'apply',

        # Enroll-related keywords
        'enrol': 'enroll',
        'enrl': 'enroll',
        'enrolll': 'enroll',

        # Join-related keywords
        'jon': 'join',
        'joing': 'join',
        'jion': 'join',

        # Register-related keywords
        'regist': 'register',
        'regstr': 'register',
        'regster': 'register',

        # Curriculum-related keywords
        'curriculm': 'curriculum',
        'curricul': 'curriculum',
        'curiculum': 'curriculum',

        # Study-related keywords
        'studi': 'study',
        'stud': 'study',
        'stdy': 'study'
    }

    # Apply spelling corrections to EVERY token
    # This ensures consistent normalization for rule matching
    normalized_tokens = []
    for token in tokens:
        corrected_token = spelling_corrections.get(token, token)
        normalized_tokens.append(corrected_token)

    return normalized_tokens


def normalize_synonyms(tokens: list[str]) -> list[str]:
    """
    Apply synonym normalization to map related words to canonical keywords.

    This function enhances FAQ matching by recognizing synonyms and mapping
    them to the canonical keywords used in the rule system.

    Args:
        tokens: List of word tokens (after spelling correction)

    Returns:
        list[str]: Tokens with synonyms mapped to canonical keywords
    """
    # Import synonym dictionary from config
    from config import SYNONYMS

    # Apply synonym mapping to each token
    normalized_tokens = []
    for token in tokens:
        # Map synonym to canonical keyword if it exists
        canonical_token = SYNONYMS.get(token, token)
        normalized_tokens.append(canonical_token)

    return normalized_tokens


# Test function for development and debugging
def test_preprocessing():
    """Test the preprocessing pipeline with sample inputs."""
    test_cases = [
        "Hello! How are the institute timings?",
        "What's the phone number for contact?",
        "Tell me about hostel accomodation and libray hours.",
        "I want to know about scholership and onine classes.",
        "What are the cours fees and admission process?"
    ]

    print("Testing Text Preprocessing Pipeline:")
    print("=" * 60)

    for i, test_input in enumerate(test_cases, 1):
        print(f"\nTest {i}:")
        print(f"Input:  '{test_input}'")

        # Apply step-by-step preprocessing for demonstration
        step1 = test_input.lower()
        print(f"Step 1 (lowercase): '{step1}'")

        step2 = remove_punctuation(step1)
        print(f"Step 2 (no punctuation): '{step2}'")

        step3 = tokenize_words(step2)
        print(f"Step 3 (tokenized): {step3}")

        step4 = remove_stopwords(step3)
        print(f"Step 4 (no stopwords): {step4}")

        step5 = normalize_spelling(step4)
        print(f"Step 5 (spelling normalized): {step5}")

        step6 = normalize_synonyms(step5)
        print(f"Step 6 (synonyms normalized): {step6}")

        final = ' '.join(step6)
        print(f"Final result: '{final}'")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    test_preprocessing()
