import unittest
from main import get_response
from preprocessing import (
    preprocess_text, remove_punctuation, tokenize_words,
    remove_stopwords, normalize_spelling
)

class TestChatbot(unittest.TestCase):
    """Unit tests for the chatbot's get_response function."""

    def test_timings_responses(self):
        """Test various timing-related queries."""
        test_cases = [
            "what are the timings",
            "when is the institute open",
            "operating hours",
            "what time does it open",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("9 AM", response)
                self.assertIn("5 PM", response)
                # Check for weekday indicators
                self.assertTrue(any(word in response.lower() for word in ["monday", "weekday", "friday"]))

    def test_fees_responses(self):
        """Test fee-related queries."""
        test_cases = [
            "how much are the fees",
            "tuition cost",
            "what is the price",
            "payment details",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("$500", response)
                # Check for month-related words
                self.assertTrue(any(word in response.lower() for word in ["month", "monthly"]))

    def test_contact_responses(self):
        """Test contact information queries."""
        test_cases = [
            "contact number",
            "phone number",
            "what is the phone",
            "call number",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("123-456-7890", response)

    def test_email_responses(self):
        """Test email queries."""
        test_cases = [
            "email id",
            "mail address",
            "contact email",
            "what is the email",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("info@institute.com", response)

    def test_help_command(self):
        """Test help/topics command."""
        test_cases = [
            "help",
            "topics",
            "what can you do",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("timings", response.lower())
                self.assertIn("fees", response.lower())
                self.assertIn("courses", response.lower())

    def test_fallback_responses(self):
        """Test fallback responses for unrecognized queries."""
        test_cases = [
            "random query",
            "something unrelated",
            "xyzabc",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("sorry", response.lower())
                self.assertIn("don't understand", response.lower())

    def test_library_timing(self):
        """Test library-specific timing queries."""
        test_cases = [
            "library timing",
            "library hours",
            "when is library open",
        ]
        for query in test_cases:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("8 AM", response)
                self.assertIn("8 PM", response)
                # Check for daily-related words
                self.assertTrue(any(word in response.lower() for word in ["daily", "every day", "all days"]))

    def test_case_insensitivity(self):
        """Test that responses are case-insensitive."""
        queries = ["TIMINGS", "Timings", "timings", "TiMiNgS"]
        for query in queries:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("9 AM", response)
                self.assertIn("5 PM", response)

    def test_whitespace_handling(self):
        """Test handling of extra whitespace."""
        queries = ["  timings  ", "\ttimings\n", "timings\t\t"]
        for query in queries:
            with self.subTest(query=query):
                response, _, _ = get_response(query)
                self.assertIn("9 AM", response)
                self.assertIn("5 PM", response)

    def test_compound_queries(self):
        """Test compound keyword queries."""
        response, _, _ = get_response("library timing hours")
        self.assertIn("8 AM", response)
        self.assertIn("8 PM", response)

        response, _, _ = get_response("exam schedule date")
        self.assertIn("website", response.lower())
        self.assertIn("notice boards", response.lower())

    def test_explainability(self):
        """Test that explainability information is returned correctly."""
        # Test a regular keyword match
        response, keyword, rule_name = get_response("what are the timings")
        self.assertIsInstance(response, str)
        self.assertIsInstance(keyword, str)
        self.assertIsInstance(rule_name, str)
        self.assertEqual(keyword, "timings")
        self.assertEqual(rule_name, "Timings Rule")

        # Test compound keyword match
        response, keyword, rule_name = get_response("library timing")
        self.assertEqual(keyword, "library timing")
        self.assertEqual(rule_name, "Library Timing Rule")

        # Test help command
        response, keyword, rule_name = get_response("help")
        self.assertEqual(keyword, "help/topics")
        self.assertEqual(rule_name, "Help Command")

        # Test fallback
        response, keyword, rule_name = get_response("unknown query")
        self.assertEqual(keyword, "none")
        self.assertEqual(rule_name, "Fallback Rule")

    def test_preprocessing_lowercase(self):
        """Test that preprocessing converts text to lowercase."""
        result = preprocess_text("HELLO World!")
        self.assertEqual(result, "hello world")

    def test_preprocessing_punctuation_removal(self):
        """Test punctuation removal in preprocessing."""
        result = remove_punctuation("Hello! How are you?")
        self.assertEqual(result, "Hello  How are you ")

    def test_preprocessing_tokenization(self):
        """Test word tokenization."""
        result = tokenize_words("hello world test")
        self.assertEqual(result, ["hello", "world", "test"])

    def test_preprocessing_stopword_removal(self):
        """Test stopword filtering."""
        tokens = ["hello", "the", "world", "is", "beautiful"]
        result = remove_stopwords(tokens)
        self.assertEqual(result, ["hello", "world", "beautiful"])

    def test_preprocessing_spelling_correction(self):
        """Test spelling normalization."""
        tokens = ["libary", "adress", "timming"]
        result = normalize_spelling(tokens)
        self.assertEqual(result, ["library", "address", "timing"])

    def test_spelling_normalization_consistency(self):
        """Test that spelling normalization is applied consistently to all keywords."""
        # Test cases for the specific misspellings mentioned in requirements
        test_cases = [
            (["timimgs"], ["timings"]),  # timimgs -> timings
            (["institue"], ["institute"]),  # institue -> institute
            (["libary"], ["library"]),  # libary -> library
            (["adress"], ["address"]),  # adress -> address
            (["contct"], ["contact"]),  # contct -> contact
            (["scholership"], ["scholarship"]),  # scholership -> scholarship
            (["plesement"], ["placement"]),  # plesement -> placement
            (["admisson"], ["admissions"]),  # admisson -> admissions
            (["corse"], ["course"]),  # corse -> course
            (["progam"], ["program"]),  # progam -> program
            (["tution"], ["tuition"]),  # tution -> tuition
            (["paymant"], ["payment"]),  # paymant -> payment
            (["hostle"], ["hostel"]),  # hostle -> hostel
            (["accomodation"], ["accommodation"]),  # accomodation -> accommodation
            (["onine"], ["online"]),  # onine -> online
            (["exm"], ["exam"]),  # exm -> exam
            (["schdule"], ["schedule"]),  # schdule -> schedule
            (["websit"], ["website"]),  # websit -> website
        ]

        for input_tokens, expected_output in test_cases:
            with self.subTest(input_tokens=input_tokens):
                result = normalize_spelling(input_tokens)
                self.assertEqual(result, expected_output,
                               f"Failed for input {input_tokens}: expected {expected_output}, got {result}")

    def test_normalized_tokens_used_for_matching(self):
        """Test that normalized tokens are actually used for rule matching."""
        # Test that misspelled keywords now match correctly
        test_cases = [
            ("what are the timimgs", "timings"),  # timimgs should match timings rule
            ("address of institue", "address"),  # institue should be normalized, address matches address
            ("libary timing", "library timing"),  # libary should match library
        ]

        for user_input, expected_keyword in test_cases:
            with self.subTest(user_input=user_input):
                response, matched_keyword, rule_name = get_response(user_input)
                self.assertEqual(matched_keyword, expected_keyword,
                               f"Input '{user_input}' should match keyword '{expected_keyword}', "
                               f"but matched '{matched_keyword}'")

    def test_preprocessing_full_pipeline(self):
        """Test complete preprocessing pipeline."""
        input_text = "Hello! What's the libary timing?"
        result = preprocess_text(input_text)
        # Should be lowercase, no punctuation, no stopwords, corrected spelling
        # "What's" becomes "what s", "what" removed as stopword, "s" remains
        expected = "hello s library timing"
        self.assertEqual(result, expected)

    def test_preprocessing_deterministic(self):
        """Test that preprocessing is deterministic."""
        input_text = "Hello! How are the LIBARY timings?"
        result1 = preprocess_text(input_text)
        result2 = preprocess_text(input_text)
        result3 = preprocess_text(input_text)
        self.assertEqual(result1, result2)
        self.assertEqual(result2, result3)

if __name__ == '__main__':
    unittest.main()
