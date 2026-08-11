"""
Utility module for the AI & Machine Learning FAQ Chatbot.
Provides dataset loaders, chat export, and error management tools.
"""

import json
import csv
import io
from pathlib import Path
from typing import List, Dict, Any, Optional
from logger import logger


def load_faqs(filepath: Path, fallback_category: str = "General") -> List[Dict[str, Any]]:
    """
    Loads and validates FAQ-style entries from a structured JSON file.

    Supports both standard FAQ objects with id/category/question/answer and
    simpler conversational datasets using input/output fields.

    Args:
        filepath (Path): Path to the JSON dataset.
        fallback_category (str): Category to use for conversational input/output entries.

    Returns:
        List[Dict[str, Any]]: List of valid FAQ entries.
    """
    if not filepath.exists():
        logger.error(f"FAQ database file not found at: {filepath}")
        raise FileNotFoundError(f"FAQ file {filepath.name} is missing.")

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            logger.error("FAQ file format invalid. Expected a JSON array.")
            raise ValueError("FAQ dataset must be a JSON array of entries.")

        valid_faqs = []
        faq_keys = {"id", "category", "question", "answer"}

        for idx, entry in enumerate(data):
            if not isinstance(entry, dict):
                logger.warning(f"Skipping index {idx}: Entry is not a dictionary.")
                continue

            if faq_keys.issubset(entry.keys()):
                question = str(entry["question"]).strip()
                answer = str(entry["answer"]).strip()
                if not question or not answer:
                    continue
                valid_entry = {
                    "id": int(entry["id"]),
                    "category": str(entry["category"]).strip(),
                    "question": question,
                    "answer": answer,
                    "tags": [str(tag).strip() for tag in entry.get("tags", [])],
                }
            elif "input" in entry and "output" in entry:
                question = str(entry["input"]).strip()
                answer = str(entry["output"]).strip()
                if not question or not answer:
                    continue
                valid_entry = {
                    "id": idx + 1,
                    "category": str(entry.get("category", fallback_category)).strip() or fallback_category,
                    "question": question,
                    "answer": answer,
                    "tags": [str(tag).strip() for tag in entry.get("tags", [])],
                }
            else:
                logger.warning(f"Skipping index {idx}: Unsupported dataset entry format.")
                continue

            valid_faqs.append(valid_entry)

        logger.info(f"Loaded {len(valid_faqs)} valid entries from {filepath.name}.")
        return valid_faqs

    except json.JSONDecodeError as decode_err:
        logger.error(f"Failed to decode JSON from FAQ database: {decode_err}")
        raise ValueError(f"JSON syntax error in FAQ file: {decode_err}")
    except Exception as e:
        logger.error(f"Unexpected error loading FAQs: {e}")
        raise


def export_chat_to_json(chat_history: List[Dict[str, Any]]) -> str:
    """
    Serializes chat history list to a pretty-printed JSON string.

    Args:
        chat_history (List[Dict[str, Any]]): List of chat message structures.

    Returns:
        str: Serialized JSON string.
    """
    try:
        return json.dumps(chat_history, indent=2, ensure_ascii=False)
    except Exception as e:
        logger.error(f"Failed to export chat to JSON: {e}")
        return "[]"


def export_chat_to_csv(chat_history: List[Dict[str, Any]]) -> str:
    """
    Serializes chat history list to a CSV string.

    Args:
        chat_history (List[Dict[str, Any]]): List of chat message structures.

    Returns:
        str: Serialized CSV string.
    """
    output = io.StringIO()
    writer = csv.writer(output)

    # Header
    writer.writerow(["Timestamp", "Role", "Message", "ConfidenceScore", "MatchedFAQ"])

    try:
        for message in chat_history:
            writer.writerow([
                message.get("timestamp", ""),
                message.get("role", ""),
                message.get("content", ""),
                message.get("confidence", ""),
                message.get("matched_faq", "")
            ])
        return output.getvalue()
    except Exception as e:
        logger.error(f"Failed to export chat to CSV: {e}")
        return ""
