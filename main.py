import logging
from config import RESPONSES, KEYWORDS, HELP_RESPONSE, FALLBACK_RESPONSE, LOGGING_CONFIG
from preprocessing import preprocess_text

# Setup logging
logging.basicConfig(**LOGGING_CONFIG)

def get_response(user_input: str) -> tuple[str, str, str]:
    """
    Generate response based on user input using DETERMINISTIC rule-based keyword matching.

    WHY DETERMINISTIC BEHAVIOR IS CRITICAL FOR RULE-BASED SYSTEMS:
    =================================================================
    1. PREDICTABILITY: Same input always produces identical output
    2. TESTABILITY: Enables reliable unit testing and debugging
    3. TRUST: Users can depend on consistent, reliable responses
    4. EXPLAINABILITY: Clear cause-effect relationships in decision making
    5. PROFESSIONAL STANDARDS: Meets requirements for transparent AI systems
    6. DEBUGGING: Easier to trace issues when behavior is consistent
    7. EDUCATION: Helps users understand rule-based AI principles
    =================================================================

    Args:
        user_input: The user's query string

    Returns:
        tuple: (response, matched_keyword, rule_name) - ALL DETERMINISTIC
    """
    # STEP 1: APPLY TEXT PREPROCESSING BEFORE KEYWORD MATCHING
    # This ensures consistent text normalization for rule-based matching
    raw_input = user_input  # Keep original for logging
    user_input = preprocess_text(user_input)  # Apply 5-step preprocessing pipeline

    # Log both raw and preprocessed input for debugging
    logging.info(f"Raw input: '{raw_input}' -> Preprocessed: '{user_input}'")

    # Help/Topics command (check before preprocessing for direct commands)
    if any(word in raw_input.lower() for word in ['help', 'topics', 'what can you do']):
        return HELP_RESPONSE, "help/topics", "Help Command"

    # Check all keywords, prioritizing compound ones (more specific)
    for response_type, keywords in KEYWORDS.items():
        for keyword in keywords:
            if keyword in user_input:
                # Prioritize compound keywords over single ones
                if ' ' in keyword:
                    response = RESPONSES[response_type]
                    return response, keyword, f"{response_type.replace('_', ' ').title()} Rule"

    # If no compound match, check single keywords
    for response_type, keywords in KEYWORDS.items():
        for keyword in keywords:
            if ' ' not in keyword and keyword in user_input:
                response = RESPONSES[response_type]
                return response, keyword, f"{response_type.replace('_', ' ').title()} Rule"

    # Default fallback response
    return FALLBACK_RESPONSE, "none", "Fallback Rule"

def main():
    """Main chat loop for the institute chatbot."""
    # Display welcome message and instructions
    print("Welcome to the Institute Chatbot!")
    print("You can ask about various institute topics like timings, fees, admissions, courses, contact, and more.")
    print("Type 'exit' to end the conversation.")

    # Continuous chat loop
    while True:
        # Get user input and strip whitespace
        user_input = input("You: ").strip()

        # Handle empty input
        if not user_input:
            print("Chatbot: Please enter a message.")
            continue

        # Check exit condition (case-insensitive)
        if user_input.lower() == 'exit':
            print("Chatbot: Thank you for chatting! Goodbye.")
            break

        # Get response and explainability info
        response, matched_keyword, rule_name = get_response(user_input)
        print(f"Chatbot: {response}")
        print(f"[Explainability] Rule: {rule_name} | Keyword: '{matched_keyword}'")

if __name__ == "__main__":
    main()
