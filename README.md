# Institute Chatbot

## Project Description

This project implements a rule-based chatbot designed to provide information about an educational institute. The chatbot is capable of answering frequently asked questions (FAQs) related to institute operations, such as timings, fees, admissions, and contact details. It is developed in Python and offers both a command-line terminal interface and a web-based graphical user interface for user interaction.

## Objective

The primary objective of this project is to demonstrate the development of a simple artificial intelligence system using rule-based logic for natural language processing. By implementing keyword-based pattern matching, the chatbot provides accurate and relevant responses to user queries without relying on machine learning models or external databases. The project serves as an educational tool for understanding basic chatbot architecture and user interface design.

## Technologies Used

- **Python**: The core programming language used for implementing the chatbot logic and interfaces.
- **Streamlit**: A Python library for creating interactive web applications with minimal code, used for the web-based user interface.
- **Logging**: Built-in Python module for user interaction logging.

## Features

- **Text Preprocessing**: 5-step preprocessing pipeline (lowercase, punctuation removal, tokenization, stopword filtering, spelling normalization) with comprehensive typo correction
- **Explainable AI**: Returns matched keyword and rule name for complete transparency
- **Fully Deterministic**: Same input ALWAYS produces identical output (crucial for rule-based systems)
- **Rule-based Logic**: Pure if/elif keyword matching with zero randomness
- **Dual Interfaces**: Both terminal (command-line) and web application versions
- **Enhanced UX**: Help command, conversation history (web), input validation, explainability display
- **Robust Architecture**: Configuration-driven responses, comprehensive logging, unit testing, error handling
- **Web UI Features**: ChatGPT-style interface with st.chat_message, st.chat_input, continuous conversation thread, collapsed sidebar, conversation history management, explainability expanders, clean design
- **Code Quality**: Type hints, docstrings, modular design, maintainable configuration files
- **Testing**: Comprehensive unit tests covering preprocessing, responses, and explainability

## Why Deterministic Behavior Matters

**For Rule-Based AI Systems, Deterministic Behavior Is Essential:**

1. **🔒 Predictability**: Same input always yields identical output
2. **🧪 Testability**: Reliable unit testing and debugging capabilities
3. **🤝 Trust**: Users can depend on consistent, professional responses
4. **📚 Explainability**: Clear cause-effect relationships in decision making
5. **⚡ Performance**: No computational overhead from randomization
6. **🔧 Maintainability**: Easier debugging when behavior is reproducible
7. **📖 Education**: Demonstrates core principles of rule-based AI

## How the Chatbot Works

The chatbot operates using a rule-based approach implemented through conditional statements. When a user inputs a query, the system performs the following steps:

1. **Input Processing**: The user input is converted to lowercase and stripped of leading/trailing whitespace.
2. **Keyword Matching**: The processed input is compared against predefined keywords using if-elif-else statements.
3. **Response Generation**: If a match is found, the corresponding predefined response is returned.
4. **Fallback Handling**: If no keywords match, a default message is provided, guiding the user to ask relevant questions.

This method ensures deterministic responses based on exact keyword presence, making the system predictable and easy to maintain.

## How to Run the Project

### Prerequisites

- Python 3.6 or higher must be installed on the system.

### Terminal Version

1. Navigate to the project directory.
2. Execute the following command:
   ```
   python main.py
   ```
3. Interact with the chatbot by typing questions. Type 'exit' to terminate the session.

### Web Application Version

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the Streamlit application:
   ```
   streamlit run app.py
   ```
3. Access the application through the local URL provided by Streamlit in a web browser.

## Project Structure

```
python-rule-chatbot/
├── main.py              # Terminal version of the chatbot
├── app.py               # Web application using Streamlit
├── config.py            # Configuration file with responses and keywords
├── test_chatbot.py      # Unit tests for chatbot functionality
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore rules
├── README.md           # Project documentation
└── viva_questions.md   # Viva questions and technical details
```

## Testing

Run the unit tests to verify chatbot functionality:

```bash
python -m unittest test_chatbot.py
```

## Sample Questions

The chatbot can respond to queries related to the following topics:

- "What are the institute timings?"
- "How much are the fees?"
- "What courses are offered?"
- "What is the contact number?"
- "Do you have hostel facilities?"
- "Where is the institute located?"
- "Tell me about scholarships."

## Limitations

- **Keyword Dependency**: The chatbot relies on specific keywords for recognition, which may not handle synonyms or complex sentence structures effectively.
- **Limited Scope**: Responses are predefined and do not adapt to new information or user context.
- **No Learning Capability**: As a rule-based system, it does not improve or learn from interactions.
- **Language Restriction**: The chatbot is designed for English queries only and does not support multilingual input.
- **No Persistence**: Conversations are not stored, and the system does not maintain session history beyond individual interactions.
