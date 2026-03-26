import streamlit as st
import logging
from datetime import datetime
from config import LOGGING_CONFIG
from preprocessing import preprocess_text

# Configure logging
logging.basicConfig(**LOGGING_CONFIG)

def generate_conversation_title(messages):
    """
    Generate a meaningful title for a conversation based on its content.

    Args:
        messages: List of message dictionaries

    Returns:
        str: Generated conversation title
    """
    if not messages:
        return "Empty Conversation"

    # Get the first user message as the basis for the title
    first_user_message = None
    for msg in messages:
        if msg["role"] == "user":
            first_user_message = msg["content"]
            break

    if not first_user_message:
        return "New Conversation"

    # Create a concise title from the first message
    title = first_user_message.strip()

    # Truncate if too long
    if len(title) > 50:
        title = title[:47] + "..."

    # If title is too short or generic, use a default
    if len(title) < 5 or title.lower() in ["hello", "hi", "hey", "test", "help"]:
        # Try to find a more meaningful message
        for msg in messages:
            if msg["role"] == "user" and len(msg["content"]) > 10:
                title = msg["content"][:47] + "..." if len(msg["content"]) > 50 else msg["content"]
                break

    return title

def get_response(user_input: str) -> tuple[str, str, str]:
    """
    Generate response based on user input using DETERMINISTIC rule-based keyword matching.

    DETERMINISTIC BEHAVIOR IS ESSENTIAL FOR RULE-BASED SYSTEMS:
    ============================================================
    • PREDICTABILITY: Same input = Same output (crucial for testing/debugging)
    • RELIABILITY: Users can trust consistent responses every time
    • EXPLAINABILITY: Clear decision logic without randomness
    • TESTABILITY: Unit tests can verify exact behavior
    • PROFESSIONALISM: Meets standards for transparent AI systems
    • EDUCATION: Teaches users about rule-based AI principles
    ============================================================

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
    logging.info(f"Web raw input: '{raw_input}' -> Preprocessed: '{user_input}'")

    # Import here to avoid circular imports
    from config import RESPONSES, KEYWORDS, HELP_RESPONSE, FALLBACK_RESPONSE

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
    """ChatGPT-style Streamlit app for the institute chatbot."""
    # Configure page with centered layout
    st.set_page_config(
        page_title="Institute Chatbot",
        page_icon="🎓",
        layout="centered",
        initial_sidebar_state="collapsed"
    )

    # Initialize conversation history management
    if 'conversations' not in st.session_state:
        st.session_state.conversations = {}
    if 'current_conversation_id' not in st.session_state:
        st.session_state.current_conversation_id = f"chat_{len(st.session_state.conversations) + 1}"
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'triggered_rules' not in st.session_state:
        st.session_state.triggered_rules = set()

    # Minimal sidebar
    with st.sidebar:
        st.title("🤖 Institute Chatbot")
        st.caption("Rule-based AI assistant for institute information")

        # New Chat button
        if st.button("💬 New Chat", use_container_width=True):
            # Save current conversation if it exists
            if st.session_state.current_conversation_id and st.session_state.messages:
                title = generate_conversation_title(st.session_state.messages)
                st.session_state.conversations[st.session_state.current_conversation_id] = {
                    'title': title,
                    'messages': st.session_state.messages.copy()
                }

            # Create new conversation
            st.session_state.current_conversation_id = f"chat_{len(st.session_state.conversations) + 1}"
            st.session_state.messages = []
            st.rerun()

        # Conversation History
        st.subheader("📚 Chat History")

        # Display conversation list
        if st.session_state.conversations:
            for conv_id, conv_data in reversed(list(st.session_state.conversations.items())):
                if st.button(
                    f"💬 {conv_data['title'][:30]}{'...' if len(conv_data['title']) > 30 else ''}",
                    key=f"load_{conv_id}",
                    use_container_width=True,
                    help=f"Load conversation: {conv_data['title']}"
                ):
                    # Save current conversation first
                    if st.session_state.current_conversation_id and st.session_state.messages:
                        title = generate_conversation_title(st.session_state.messages)
                        st.session_state.conversations[st.session_state.current_conversation_id] = {
                            'title': title,
                            'messages': st.session_state.messages.copy()
                        }

                    # Load selected conversation
                    st.session_state.current_conversation_id = conv_id
                    st.session_state.messages = conv_data['messages'].copy()
                    st.rerun()
        else:
            st.caption("No previous chats")

        st.divider()

        # Clear chat button
        if st.button("🗑️ Clear Chat", use_container_width=True):
            # Save current conversation before clearing
            if st.session_state.current_conversation_id and st.session_state.messages:
                title = generate_conversation_title(st.session_state.messages)
                st.session_state.conversations[st.session_state.current_conversation_id] = {
                    'title': title,
                    'messages': st.session_state.messages.copy()
                }

            st.session_state.messages = []
            st.session_state.triggered_rules = set()  # Reset triggered rules
            st.rerun()

        st.divider()

        # Conversation Summary and Suggestions
        with st.expander("📊 Conversation Summary", expanded=False):
            triggered = st.session_state.triggered_rules

            # Define all available rule categories
            all_rules = {
                "timings": "Operating hours and schedules",
                "fees": "Tuition costs and payment details",
                "admissions": "Enrollment and application process",
                "courses": "Available programs and subjects",
                "contact_number": "Phone contact information",
                "email": "Email address details",
                "address": "Physical location and directions",
                "hostel": "Accommodation and housing facilities",
                "library_timing": "Library opening hours",
                "placement": "Career assistance and job placement",
                "scholarships": "Financial aid and scholarship programs",
                "online_classes": "Distance learning options",
                "exam_schedule": "Test and examination timetables",
                "website": "Online resources and web portal"
            }

            if triggered:
                st.markdown("**Topics Discussed:**")
                discussed_topics = []
                for rule in sorted(triggered):
                    if rule in all_rules:
                        discussed_topics.append(f"• {rule.replace('_', ' ').title()}")
                if discussed_topics:
                    st.markdown("\n".join(discussed_topics))
                else:
                    st.caption("No specific topics discussed yet.")

                # Calculate message count and topics covered
                total_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
                coverage = len(triggered) / len(all_rules) * 100

                st.caption(f"💬 {total_messages} questions asked • 📈 {len(triggered)} topics covered")
                st.caption(".1f")
            else:
                st.caption("No topics discussed yet. Start a conversation!")

            # Suggested topics (rules not yet triggered)
            untriggered = set(all_rules.keys()) - triggered
            if untriggered:
                st.markdown("**Suggested Topics:**")
                suggestions = []
                for rule in sorted(untriggered)[:5]:  # Show up to 5 suggestions
                    suggestions.append(f"• {rule.replace('_', ' ').title()}")
                st.markdown("\n".join(suggestions))

                if len(untriggered) > 5:
                    st.caption(f"... and {len(untriggered) - 5} more topics available")
            else:
                st.success("🎉 You've explored all available topics!")

    # Main chat interface - ChatGPT style layout
    st.title("🎓 Institute Assistant")
    st.caption("Ask me about institute timings, courses, fees, admissions, and more!")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # CRITICAL: Handle st.chat_input BEFORE rendering chat history
    # This ensures messages are processed and displayed immediately
    if prompt := st.chat_input("Ask me anything about the institute..."):
        # Immediately append user message to session state with timestamp
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now()
        })

        # Show typing indicator before generating response
        typing_placeholder = st.empty()
        typing_placeholder.markdown("🤖 *Bot is typing...*")

        # Simulate typing delay
        import time
        time.sleep(0.8)

        # Clear typing indicator and generate response
        typing_placeholder.empty()

        # Generate response immediately
        with st.spinner("Thinking..."):
            response, matched_keyword, rule_name = get_response(prompt)

            # Track triggered rule for conversation summary
            if matched_keyword != "none":  # Only track actual rule matches
                # Extract base rule name (remove " Rule" suffix and convert to snake_case)
                base_rule = rule_name.lower().replace(" rule", "").replace(" ", "_")
                st.session_state.triggered_rules.add(base_rule)

            # Immediately append bot response to session state
            st.session_state.messages.append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now(),
                "explainability": {
                    "keyword": matched_keyword,
                    "rule": rule_name
                }
            })

            # Auto-save conversation to history after each exchange
            if st.session_state.current_conversation_id and st.session_state.messages:
                title = generate_conversation_title(st.session_state.messages)
                st.session_state.conversations[st.session_state.current_conversation_id] = {
                    'title': title,
                    'messages': st.session_state.messages.copy()
                }

    # ChatGPT-style layout: Render chat history AFTER state updates
    # Create a container for the chat area that takes up available space
    chat_container = st.container()

    with chat_container:
        # Display chat messages from history with proper spacing
        if st.session_state.messages:
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

                    # Display timestamp subtly below message
                    if "timestamp" in message:
                        timestamp_str = message["timestamp"].strftime("%I:%M %p")
                        st.caption(f"*{timestamp_str}*")

                    # Show explainability for assistant messages
                    if message["role"] == "assistant" and "explainability" in message:
                        with st.expander("🔍 How this answer was chosen", expanded=False):
                            st.caption(f"**Rule:** {message['explainability']['rule']}")
                            st.caption(f"**Keyword:** '{message['explainability']['keyword']}'")
                            st.caption("**Method:** Keyword-based pattern matching")
        else:
            # Welcome message when no conversation yet
            with st.chat_message("assistant"):
                st.markdown("👋 Hello! I'm your Institute Assistant. Ask me anything about institute timings, courses, fees, admissions, and more!")

if __name__ == "__main__":
    main()
