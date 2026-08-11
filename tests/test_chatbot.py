"""
Unit test suite for the AI & Machine Learning FAQ Chatbot.
Tests preprocessing pipeline, TF-IDF representations, and query similarity matching.
"""

import unittest
from config import SIMILARITY_THRESHOLD, FALLBACK_ANSWER
from preprocess import TextPreprocessor
from chatbot import FAQChatbot


class TestFAQChatbot(unittest.TestCase):
    """
    Suite of test cases to verify the NLP pipeline and similarity engine.
    """

    @classmethod
    def setUpClass(cls) -> None:
        """
        Initializes chatbot instance once for the entire test class to save startup time.
        """
        cls.chatbot = FAQChatbot()
        cls.preprocessor = TextPreprocessor()

    def test_text_cleaning(self) -> None:
        """
        Tests if the preprocessor correctly downcases and removes punctuation.
        """
        raw_text = "What is Neural Network!?... (ANN)"
        expected = "what is neural network ann"
        cleaned = self.preprocessor.clean_text(raw_text)
        self.assertEqual(cleaned, expected)

    def test_stop_words_removal(self) -> None:
        """
        Tests if common English stop words are filtered out.
        """
        tokens = ["what", "is", "machine", "learning"]
        expected = ["machine", "learning"]
        filtered = self.preprocessor.remove_stopwords(tokens)
        self.assertEqual(filtered, expected)

    def test_lemmatization(self) -> None:
        """
        Tests if tokens are lemmatized to their base dictionary form.
        """
        tokens = ["studies", "learning", "networks"]
        # 'studies' -> 'study', 'learning' -> 'learn', 'networks' -> 'network'
        lemmatized = self.preprocessor.lemmatize_tokens(tokens)
        self.assertIn("study", lemmatized)
        self.assertIn("learn", lemmatized)
        self.assertIn("network", lemmatized)

    def test_exact_match(self) -> None:
        """
        Tests if querying an exact question in the database returns that question
        with high confidence (>= 0.90).
        """
        query = "What is Artificial Intelligence (AI)?"
        result = self.chatbot.query(query, category_filter="All")
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["matched_question"], "What is Artificial Intelligence (AI)?")
        self.assertGreaterEqual(result["confidence"], 0.95)

    def test_approximate_match(self) -> None:
        """
        Tests if a paraphrased query successfully matches the target question.
        """
        query = "Can you explain machine learning?"
        result = self.chatbot.query(query, category_filter="All")
        
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["matched_question"], "What is Machine Learning (ML)?")
        self.assertGreaterEqual(result["confidence"], 0.80)

    def test_low_confidence_fallback(self) -> None:
        """
        Tests if out-of-domain queries (e.g. cooking, travel) fall below
        the similarity threshold and trigger the fallback answer.
        """
        query = "How do I make a chocolate cake?"
        result = self.chatbot.query(query, category_filter="All")
        
        self.assertEqual(result["status"], "low_confidence")
        self.assertEqual(result["answer"], FALLBACK_ANSWER)
        self.assertLess(result["confidence"], SIMILARITY_THRESHOLD)

    def test_category_filtering(self) -> None:
        """
        Tests if category filter restricts queries and prevents cross-category matching.
        """
        # Searching "What is PyTorch?" inside "Python" category should fallback (or not match PyTorch FAQ),
        # but inside "PyTorch" category it matches perfectly.
        query = "What is PyTorch?"
        
        # 1. Under "Python" filter
        result_python = self.chatbot.query(query, category_filter="Python")
        # PyTorch FAQ is under "PyTorch" category, so under Python filter it should either match
        # nothing above threshold or match some general Python question, not the PyTorch one.
        if result_python["status"] == "success":
            self.assertNotEqual(result_python["matched_question"], "What is PyTorch?")
        else:
            self.assertEqual(result_python["status"], "low_confidence")

        # 2. Under "PyTorch" filter
        result_pytorch = self.chatbot.query(query, category_filter="PyTorch")
        self.assertEqual(result_pytorch["status"], "success")
        self.assertEqual(result_pytorch["matched_question"], "What is PyTorch?")

    def test_general_guidance_response(self) -> None:
        """
        Tests that broad beginner questions receive a helpful guidance answer instead of a fallback excuse.
        """
        query = "How can I start learning AI and machine learning?"
        result = self.chatbot.query(query, category_filter="All")

        self.assertNotEqual(result["status"], "low_confidence")
        self.assertIn("Python", result["answer"])

    def test_conversational_dataset_match(self) -> None:
        """
        Tests that greeting-style prompts from the new dataset are included in the knowledge base.
        """
        result = self.chatbot.query("Hello", category_filter="All")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["matched_question"], "Hello")


if __name__ == "__main__":
    unittest.main()
