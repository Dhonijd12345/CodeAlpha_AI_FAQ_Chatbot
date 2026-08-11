"""
Similarity module for the AI & Machine Learning FAQ Chatbot.
Computes cosine similarity between queries and the FAQ database.
"""

from typing import Tuple
import numpy as np
import scipy.sparse
from sklearn.metrics.pairwise import cosine_similarity
from logger import logger


def calculate_cosine_similarity(
    query_vector: scipy.sparse.csr_matrix,
    corpus_matrix: scipy.sparse.csr_matrix
) -> Tuple[int, float]:
    """
    Computes cosine similarity between a single query vector and a corpus matrix.
    Returns the index of the highest similarity match along with its score.

    Args:
        query_vector (scipy.sparse.csr_matrix): TF-IDF vector of the query (1 x vocabulary_size).
        corpus_matrix (scipy.sparse.csr_matrix): TF-IDF matrix of the corpus (num_faqs x vocabulary_size).

    Returns:
        Tuple[int, float]: (best_match_index, similarity_score).
    """
    if query_vector.shape[1] != corpus_matrix.shape[1]:
        logger.error(
            f"Dimension mismatch in similarity calculation. "
            f"Query dimension: {query_vector.shape[1]}, Corpus dimension: {corpus_matrix.shape[1]}."
        )
        raise ValueError("Query vector and corpus matrix must have matching vocabulary dimensions.")

    try:
        # Calculate cosine similarity of query against all rows of the corpus matrix
        # Output shape: 1 x num_faqs
        similarities = cosine_similarity(query_vector, corpus_matrix).flatten()

        # Find index of the highest similarity score
        best_index = int(np.argmax(similarities))
        best_score = float(similarities[best_index])

        logger.debug(f"Similarity search finished. Best index: {best_index}, Score: {best_score:.4f}")
        return best_index, best_score

    except Exception as e:
        logger.error(f"Error during cosine similarity computation: {e}")
        raise
