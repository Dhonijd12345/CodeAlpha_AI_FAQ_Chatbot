"""
TF-IDF Vectorization module for the AI & Machine Learning FAQ Chatbot.
Wraps Scikit-learn's TfidfVectorizer with robust error handling.
"""

from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
import scipy.sparse
from logger import logger


class FAQVectorizer:
    """
    Manages fitting, transforming, and querying the TF-IDF representation
    of the FAQ question corpus.
    """

    def __init__(self) -> None:
        """
        Initializes the TF-IDF Vectorizer with default parameters.
        Uses sublinear term frequency scaling for robust text weight distribution.
        """
        self.vectorizer = TfidfVectorizer(
            lowercase=False,        # Text is already lowercased in the preprocessing stage
            token_pattern=r"\S+",   # Tokenize on whitespace as preprocessor yields space-separated tokens
            sublinear_tf=True,      # Apply sublinear scaling to reduce effect of highly repeated words
            use_idf=True,
            ngram_range=(1, 2)      # Capture unigrams and bigrams to improve keyword context matching
        )
        self.is_fit = False
        logger.debug("FAQVectorizer instantiated with sublinear TF scaling.")

    def fit(self, corpus: List[str]) -> None:
        """
        Learns the vocabulary and IDF weights from the preprocessed corpus.

        Args:
            corpus (List[str]): List of preprocessed document strings.
        """
        if not corpus:
            logger.error("Empty corpus passed to fit(). Vectorizer cannot be initialized.")
            raise ValueError("Corpus cannot be empty.")

        try:
            self.vectorizer.fit(corpus)
            self.is_fit = True
            logger.info(f"FAQVectorizer successfully fitted on corpus of size {len(corpus)}.")
        except Exception as e:
            logger.error(f"Error occurred during vectorizer fit(): {e}")
            raise

    def transform(self, texts: List[str]) -> scipy.sparse.csr_matrix:
        """
        Transforms texts to a TF-IDF document-term matrix.

        Args:
            texts (List[str]): List of text strings to transform.

        Returns:
            scipy.sparse.csr_matrix: Sparse TF-IDF matrix.
        """
        if not self.is_fit:
            logger.error("Attempted to transform text with an unfitted vectorizer.")
            raise RuntimeError("Vectorizer must be fitted before transformation.")

        try:
            return self.vectorizer.transform(texts)
        except Exception as e:
            logger.error(f"Error occurred during vectorizer transform(): {e}")
            raise

    def fit_transform(self, corpus: List[str]) -> scipy.sparse.csr_matrix:
        """
        Fits on the corpus and transforms it in one single call.

        Args:
            corpus (List[str]): Preprocessed corpus.

        Returns:
            scipy.sparse.csr_matrix: Sparse TF-IDF matrix of the corpus.
        """
        try:
            matrix = self.vectorizer.fit_transform(corpus)
            self.is_fit = True
            logger.info(f"FAQVectorizer successfully fitted and transformed corpus of size {len(corpus)}.")
            return matrix
        except Exception as e:
            logger.error(f"Error during fit_transform(): {e}")
            raise
