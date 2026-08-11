"""
Chatbot orchestrator module for the AI & Machine Learning FAQ Chatbot.
Ties together NLP preprocessing, vectorization, and similarity engines.
"""

from typing import Dict, Any, List, Optional
import scipy.sparse
from config import FAQ_PATH, DATASET_PATH, SIMILARITY_THRESHOLD, FALLBACK_ANSWER
from logger import logger
from utils import load_faqs
from preprocess import TextPreprocessor
from vectorizer import FAQVectorizer
from similarity import calculate_cosine_similarity


class FAQChatbot:
    """
    Main orchestrator that coordinates dataset operations, preprocessing,
    text vectorization, and similarity queries.
    """

    def __init__(self) -> None:
        """
        Initializes the chatbot, loads FAQs, and precomputes the TF-IDF representation.
        """
        logger.info("Initializing FAQChatbot orchestrator...")
        
        # Load FAQs from disk
        try:
            faq_entries = load_faqs(FAQ_PATH)
            dataset_entries = load_faqs(DATASET_PATH, fallback_category="General Conversation")
            merged_faqs = faq_entries + dataset_entries

            # Deduplicate by normalized question/answer pair
            seen = set()
            deduped = []
            for entry in merged_faqs:
                key = (entry["question"].strip().lower(), entry["answer"].strip().lower())
                if key in seen:
                    continue
                seen.add(key)
                deduped.append(entry)

            self.faqs = deduped
        except Exception as e:
            logger.critical(f"Fatal error: Chatbot could not load FAQ dataset: {e}")
            self.faqs = []
            
        # Instantiate dependencies
        self.preprocessor = TextPreprocessor()
        self.vectorizer = FAQVectorizer()
        
        # Internal state for precomputed items
        self.preprocessed_corpus: List[str] = []
        self.corpus_matrix: scipy.sparse.csr_matrix = None
        
        if self.faqs:
            self._initialize_vector_space()
        else:
            logger.warning("FAQ database empty. Similarity matches will fail.")

    def _tokenize_for_match(self, text: str) -> List[str]:
        """Convert a question into a normalized token list for overlap-based scoring."""
        cleaned = self.preprocessor.clean_text(text)
        tokens = self.preprocessor.tokenize(cleaned)
        filtered_tokens = self.preprocessor.remove_stopwords(tokens)
        return self.preprocessor.lemmatize_tokens(filtered_tokens)

    def _score_match(
        self,
        user_query: str,
        faq_question: str,
        semantic_confidence: float,
        query_tokens: List[str],
        faq_tokens: List[str],
    ) -> float:
        """Combine semantic similarity with keyword overlap to produce a stronger ranking score."""
        normalized_query = self.preprocessor.clean_text(user_query).lower()
        normalized_question = self.preprocessor.clean_text(faq_question).lower()

        if normalized_query == normalized_question:
            return 0.99

        if normalized_query in normalized_question or normalized_question in normalized_query:
            return 0.95

        query_set = set(query_tokens)
        faq_set = set(faq_tokens)

        if query_set and faq_set:
            overlap = len(query_set & faq_set) / len(query_set | faq_set)
        else:
            overlap = 0.0

        shared_terms = sum(1 for term in query_set if term in faq_set)
        overlap_bonus = min(0.15, shared_terms * 0.03)

        phrase_bonus = 0.08 if any(term in normalized_question for term in normalized_query.split()) else 0.0
        combined_score = (semantic_confidence * 0.60) + (overlap * 0.30) + overlap_bonus + phrase_bonus
        return max(0.0, min(1.0, combined_score))

    def _initialize_vector_space(self) -> None:
        """
        Processes corpus questions and fits the TF-IDF vectorizer.
        This runs once during app startup to optimize search times.
        """
        logger.info("Precomputating text representations for FAQ corpus...")
        try:
            # Preprocess every question in the dataset
            self.preprocessed_corpus = [
                self.preprocessor.preprocess(faq["question"]) for faq in self.faqs
            ]
            
            # Compute TF-IDF matrix for the entire corpus
            self.corpus_matrix = self.vectorizer.fit_transform(self.preprocessed_corpus)
            logger.info("FAQ vector space successfully initialized.")
        except Exception as e:
            logger.error(f"Failed to initialize vector space: {e}")
            self.corpus_matrix = None

    def _build_guidance_response(self, user_query: str) -> Optional[Dict[str, Any]]:
        """Return a helpful guidance answer for broad learning or career questions."""
        normalized_query = self.preprocessor.clean_text(user_query).lower()

        if any(term in normalized_query for term in ["start learning", "get started", "begin learning", "study plan", "roadmap", "learn ai", "learn machine learning", "learn ml"]):
            return {
                "matched_question": "Learning roadmap for AI and machine learning",
                "answer": (
                    "A practical way to start is: 1) learn Python, 2) build a strong foundation in math and statistics, "
                    "3) study data handling with NumPy and pandas, 4) explore machine learning with scikit-learn, "
                    "5) move into deep learning with PyTorch or TensorFlow, and 6) complete small projects such as "
                    "classifiers, chatbots, or image recognition systems."
                ),
                "confidence": 0.82,
                "category": "Career Guidance",
                "status": "success"
            }

        if any(term in normalized_query for term in ["difference between ai", "difference between ml", "difference between deep learning", "ai vs ml", "ml vs dl", "ai and machine learning", "machine learning and deep learning"]):
            return {
                "matched_question": "AI, ML, and deep learning overview",
                "answer": (
                    "AI is the broad field of creating intelligent systems. Machine learning is a subset of AI focused on learning patterns from data. "
                    "Deep learning is a subset of machine learning that uses neural networks with many layers to solve more complex tasks such as image, speech, and language understanding."
                ),
                "confidence": 0.80,
                "category": "Career Guidance",
                "status": "success"
            }

        if any(term in normalized_query for term in ["career", "job", "interview", "resume", "portfolio", "hire", "profession"]):
            return {
                "matched_question": "Career guidance for technology roles",
                "answer": (
                    "For a strong technology career, focus on one core path such as software engineering, data science, AI, cybersecurity, or cloud engineering. "
                    "Build a portfolio with real projects, learn to explain your work clearly, and practice problem-solving with coding interviews and system design questions."
                ),
                "confidence": 0.79,
                "category": "Career Guidance",
                "status": "success"
            }

        return None

    def query(self, user_query: str, category_filter: str = "All") -> Dict[str, Any]:
        """
        Processes a user query, calculates similarities, and returns the best matching FAQ.

        Args:
            user_query (str): The raw text input from the user.
            category_filter (str): Filter matching queries only within a specific category.

        Returns:
            Dict[str, Any]: Contains:
                - 'query': Raw user query.
                - 'matched_question': The FAQ question matched (None if below threshold).
                - 'answer': The matched FAQ answer or fallback answer.
                - 'confidence': Cosine similarity score.
                - 'category': Matched FAQ category (None if below threshold).
                - 'status': Status indicator ('success' or 'low_confidence').
        """
        # Edge Case: Empty input check
        if not user_query.strip():
            logger.warning("Empty query received.")
            return {
                "query": user_query,
                "matched_question": None,
                "answer": "Please enter a valid question.",
                "confidence": 0.0,
                "category": None,
                "status": "empty_input"
            }

        # Check if vectors were properly initialized
        if self.corpus_matrix is None or not self.faqs:
            logger.error("Query failed: Corpus vector space is not initialized.")
            return {
                "query": user_query,
                "matched_question": None,
                "answer": "System is currently unavailable. Please try again later.",
                "confidence": 0.0,
                "category": None,
                "status": "error"
            }

        logger.info(f"Received query: '{user_query}' (Category Filter: '{category_filter}')")

        try:
            # 1. Preprocess user query
            cleaned_query = self.preprocessor.preprocess(user_query)
            logger.debug(f"Preprocessed query: '{cleaned_query}'")

            # Handle edge case where query reduces to empty after cleaning (e.g., only stop words / punctuation)
            if not cleaned_query.strip():
                logger.info("Query reduced to empty string after preprocessing. Returning fallback.")
                return {
                    "query": user_query,
                    "matched_question": None,
                    "answer": FALLBACK_ANSWER,
                    "confidence": 0.0,
                    "category": None,
                    "status": "low_confidence"
                }

            # 2. Vectorize user query
            query_vector = self.vectorizer.transform([cleaned_query])

            # 3. Apply category filtering if selected
            if category_filter and category_filter != "All":
                indices = [i for i, faq in enumerate(self.faqs) if faq["category"] == category_filter]
                if not indices:
                    logger.warning(f"No FAQs found under category: {category_filter}")
                    return {
                        "query": user_query,
                        "matched_question": None,
                        "answer": FALLBACK_ANSWER,
                        "confidence": 0.0,
                        "category": None,
                        "status": "low_confidence"
                    }
                active_matrix = self.corpus_matrix[indices, :]
            else:
                indices = list(range(len(self.faqs)))
                active_matrix = self.corpus_matrix

            # 4. Calculate semantic similarity
            relative_idx, semantic_confidence = calculate_cosine_similarity(query_vector, active_matrix)
            absolute_idx = indices[relative_idx]
            matched_faq = self.faqs[absolute_idx]

            # 5. Blend semantic relevance with keyword overlap for stronger retrieval quality
            query_tokens = self._tokenize_for_match(user_query)
            faq_tokens = self._tokenize_for_match(matched_faq["question"])
            confidence = self._score_match(user_query, matched_faq["question"], semantic_confidence, query_tokens, faq_tokens)

            logger.info(
                f"Top Match: '{matched_faq['question']}' | Category: '{matched_faq['category']}' | Semantic: {semantic_confidence:.4f} | Hybrid: {confidence:.4f}"
            )

            # 6. Guidance response for broad learning and career questions
            guidance_response = self._build_guidance_response(user_query)
            if guidance_response is not None:
                logger.info("Using guided response for broad learning or career question.")
                return {
                    "query": user_query,
                    "matched_question": guidance_response["matched_question"],
                    "answer": guidance_response["answer"],
                    "confidence": guidance_response["confidence"],
                    "category": guidance_response["category"],
                    "status": guidance_response["status"]
                }

            # 7. Threshold enforcement
            if confidence < SIMILARITY_THRESHOLD:
                logger.info(f"Match confidence {confidence:.4f} is below threshold ({SIMILARITY_THRESHOLD}). Returning fallback.")
                return {
                    "query": user_query,
                    "matched_question": None,
                    "answer": FALLBACK_ANSWER,
                    "confidence": confidence,
                    "category": None,
                    "status": "low_confidence"
                }

            return {
                "query": user_query,
                "matched_question": matched_faq["question"],
                "answer": matched_faq["answer"],
                "confidence": confidence,
                "category": matched_faq["category"],
                "status": "success"
            }

        except Exception as query_err:
            logger.error(f"Error occurred during query handling: {query_err}")
            return {
                "query": user_query,
                "matched_question": None,
                "answer": "An unexpected error occurred while processing your request.",
                "confidence": 0.0,
                "category": None,
                "status": "error"
            }
  