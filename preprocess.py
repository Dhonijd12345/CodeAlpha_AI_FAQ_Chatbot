"""
Preprocessing module for the AI & Machine Learning FAQ Chatbot.
Handles dynamic NLTK resource installation and text normalization.
"""

import re
import string
import logging
from typing import List
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

from config import NLTK_DATA_DIR
from logger import logger

# Add our custom local directory to NLTK's lookup paths
nltk.data.path.append(str(NLTK_DATA_DIR))


def download_nltk_resources() -> None:
    """
    Downloads required NLTK resources dynamically if they are missing.
    Ensures the application is portable and works in offline/restricted environments.
    """
    resources = {
        "tokenizers/punkt": "punkt",
        "corpora/stopwords": "stopwords",
        "corpora/wordnet": "wordnet",
        "corpora/omw-1.4": "omw-1.4",
    }

    for path, package in resources.items():
        try:
            # Check if resource exists in the path
            nltk.data.find(path)
            logger.debug(f"NLTK resource '{package}' already available.")
        except LookupError:
            logger.info(f"NLTK resource '{package}' not found. Downloading...")
            try:
                nltk.download(package, download_dir=str(NLTK_DATA_DIR), quiet=True)
                logger.info(f"Successfully downloaded '{package}' to {NLTK_DATA_DIR}.")
            except Exception as download_err:
                logger.error(
                    f"Failed to download NLTK resource '{package}': {download_err}. "
                    "Fallback methods will be used."
                )


# Execute NLTK downloads on module import
download_nltk_resources()


class TextPreprocessor:
    """
    NLP pipeline for cleaning, tokenizing, filtering, and lemmatizing text.
    """

    def __init__(self) -> None:
        """
        Initializes the preprocessor with lemmatizers and stop words.
        Provides robust fallbacks if downloads fail.
        """
        # Fallback empty set for stopwords
        try:
            self.stop_words = set(stopwords.words("english"))
        except Exception as e:
            logger.warning(f"Could not load NLTK stopwords, using fallback basic list. Error: {e}")
            self.stop_words = {
                "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours",
                "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself",
                "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this",
                "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have",
                "has", "had", "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if",
                "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about", "against",
                "between", "into", "through", "during", "before", "after", "above", "below", "to", "from",
                "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once"
            }

        # Fallback lemmatizer
        try:
            self.lemmatizer = WordNetLemmatizer()
            # Test run
            self.lemmatizer.lemmatize("testing")
        except Exception as e:
            logger.warning(f"WordNetLemmatizer could not be initialized, using dummy fallback. Error: {e}")
            self.lemmatizer = None

    def clean_text(self, text: str) -> str:
        """
        Performs basic string cleaning: lowercase conversion, special character removal,
        and whitespace normalization.

        Args:
            text (str): Raw input text.

        Returns:
            str: Cleaned text.
        """
        if not text:
            return ""

        # Lowercase conversion
        text = text.lower()

        # Remove punctuation by replacing punctuation chars with whitespace
        # and removing double-spaces to keep token boundary positions
        translator = str.maketrans(string.punctuation, " " * len(string.punctuation))
        text = text.translate(translator)

        # Whitespace normalization
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def tokenize(self, text: str) -> List[str]:
        """
        Tokenizes the input text into a list of words.

        Args:
            text (str): Cleaned text.

        Returns:
            list[str]: Word tokens.
        """
        if not text:
            return []

        try:
            return word_tokenize(text)
        except Exception as e:
            # Fallback simple split on whitespace if NLTK tokenizer fails
            logger.debug(f"NLTK tokenization failed, falling back to regex word extraction. Detail: {e}")
            return re.findall(r"\b\w+\b", text)

    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """
        Filters out stop words from a list of tokens.

        Args:
            tokens (list[str]): List of tokens.

        Returns:
            list[str]: Filtered tokens.
        """
        return [token for token in tokens if token not in self.stop_words]

    def lemmatize_tokens(self, tokens: List[str]) -> List[str]:
        """
        Lemmatizes a list of tokens to their base dictionary forms.

        Args:
            tokens (list[str]): Filtered word tokens.

        Returns:
            list[str]: Lemmatized tokens.
        """
        if not self.lemmatizer:
            return tokens  # Pass-through if lemmatizer is unavailable

        lemmatized = []
        for token in tokens:
            try:
                # Lemmatize as noun (default) and as verb to catch variations
                lemma = self.lemmatizer.lemmatize(token, pos="v")
                lemma = self.lemmatizer.lemmatize(lemma, pos="n")
                lemmatized.append(lemma)
            except Exception:
                lemmatized.append(token)
        return lemmatized

    def preprocess(self, text: str) -> str:
        """
        Runs the complete NLP pipeline on raw text.
        Returns a single space-separated string of preprocessed lemmas.

        Args:
            text (str): Raw input string.

        Returns:
            str: Preprocessed string.
        """
        cleaned = self.clean_text(text)
        tokens = self.tokenize(cleaned)
        filtered_tokens = self.remove_stopwords(tokens)
        lemmatized_tokens = self.lemmatize_tokens(filtered_tokens)
        return " ".join(lemmatized_tokens)
