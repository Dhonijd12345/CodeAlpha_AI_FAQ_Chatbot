"""
Configuration module for the AI & Machine Learning FAQ Chatbot.
Defines all constants, file paths, and settings.
"""

from pathlib import Path

# Base Directories
BASE_DIR = Path(__file__).resolve().parent
LOGS_DIR = BASE_DIR / "logs"
ASSETS_DIR = BASE_DIR / "assets"
DOCS_DIR = BASE_DIR / "docs"

# Ensure directories exist
LOGS_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)
DOCS_DIR.mkdir(parents=True, exist_ok=True)

# File Paths
FAQ_PATH = BASE_DIR / "faq.json"
DATASET_PATH = BASE_DIR / "dataset.json"
LOG_FILE = LOGS_DIR / "chatbot.log"

# NLP Configuration
NLTK_DATA_DIR = BASE_DIR / "nltk_data"
NLTK_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Similarity Settings
SIMILARITY_THRESHOLD = 0.60
FALLBACK_ANSWER = (
    "That topic is a bit outside my current FAQ set. Try a more specific question or ask about AI, cloud, cybersecurity, robotics, blockchain, biotech, or web development."
)

# App UI Settings
APP_TITLE = "Global Tech Knowledge Assistant"
APP_SUBTITLE = "Ask anything about AI, machine learning, cloud, cybersecurity, blockchain, robotics, biotech, quantum, and modern technology."

AVATAR_USER = "user"
AVATAR_BOT = "assistant"

# FAQ Categories
FAQ_CATEGORIES = [
    "All",
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Neural Networks",
    "Computer Vision",
    "Natural Language Processing",
    "Generative AI",
    "Large Language Models",
    "Prompt Engineering",
    "Agentic AI",
    "Multimodal AI",
    "Python",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Data Science",
    "MLOps",
    "Model Evaluation",
    "AI Ethics",
    "Cloud AI",
    "Cloud Computing",
    "Quantum Computing",
    "Biotechnology",
    "Edge Computing",
    "Advanced Robotics",
    "Cybersecurity",
    "Blockchain",
    "Internet of Things",
    "Software Engineering",
    "DevOps",
    "Data Engineering",
    "Web Development",
    "Database Systems",
    "Networking",
    "Operating Systems",
    "Interview Questions",
    "Career Guidance",
]
