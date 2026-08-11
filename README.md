<!-- ========================================================= -->
<!--                AI & Machine Learning FAQ Chatbot          -->
<!-- ========================================================= -->

<p align="center">

<img src="assets/banner/github-banner.png" width="100%" alt="AI FAQ Chatbot B anner"/>

</p>

<h1 align="center">
🤖 AI & Machine Learning FAQ Chatbot
</h1>

<h3 align="center">

An Intelligent NLP-powered FAQ Chatbot built using Python, Streamlit, NLTK, and Scikit-learn.

Developed as part of the **CodeAlpha Artificial Intelligence Internship**.

</h3>

---

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

![NLTK](https://img.shields.io/badge/NLTK-NLP-success?style=for-the-badge)

![Machine Learning](https://img.shields.io/badge/Machine-Learning-blueviolet?style=for-the-badge)

![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

![CodeAlpha](https://img.shields.io/badge/CodeAlpha-AI%20Internship-blue?style=for-the-badge)

</div>

---

# 🌟 Project Overview

The **AI & Machine Learning FAQ Chatbot** is an intelligent semantic search application that helps users quickly find accurate answers to Artificial Intelligence and Machine Learning questions.

Unlike traditional keyword-based search systems, this chatbot understands user intent using **Natural Language Processing (NLP)** techniques and retrieves the most relevant answer from a curated FAQ knowledge base.

The application is built using **Python**, **Streamlit**, **NLTK**, and **Scikit-learn**, providing an interactive web interface with fast response times and reliable semantic matching.

This project demonstrates practical implementation of:

- Artificial Intelligence
- Natural Language Processing
- Information Retrieval
- Machine Learning
- Semantic Search
- Vector Space Models

Developed as part of the **CodeAlpha Artificial Intelligence Internship**, this project showcases real-world AI concepts while following clean software engineering practices.

---

# 🎯 Project Highlights

✅ Interactive Streamlit Interface

✅ NLP-based Text Processing

✅ TF-IDF Vectorization

✅ Cosine Similarity Matching

✅ 140+ AI & ML Frequently Asked Questions

✅ 28 Technical Categories

✅ Smart Confidence Score

✅ Fast Semantic Retrieval

✅ Modular Python Architecture

✅ Professional Documentation

---

# 📖 Table of Contents

- Project Overview
- Abstract
- Problem Statement
- Proposed Solution
- Features
- Objectives
- System Architecture
- Folder Structure
- Technology Stack
- Installation
- Usage
- Working Principle
- Testing
- Screenshots
- Demo
- Advantages
- Limitations
- Future Scope
- Learning Outcomes
- Repository Information
- Author
- License

---

# 📝 Abstract

Searching for accurate answers within a large FAQ dataset becomes increasingly difficult when users phrase questions differently from the stored data.

Traditional keyword-based search systems often fail because they rely on exact word matching, while modern Large Language Models (LLMs) may generate inaccurate or hallucinated responses.

The **AI & Machine Learning FAQ Chatbot** addresses this challenge by implementing a semantic retrieval pipeline that combines Natural Language Processing techniques with classical Machine Learning algorithms.

User queries undergo preprocessing, including normalization, tokenization, stop-word removal, and WordNet lemmatization. The processed text is transformed into TF-IDF vectors, and cosine similarity is used to identify the most relevant FAQ from a curated dataset containing over **140 questions across 28 AI and Machine Learning categories**.

To ensure reliable responses, the chatbot employs a configurable confidence threshold. When similarity scores fall below the threshold, the application safely returns a fallback response instead of generating potentially misleading information.

The result is a lightweight, accurate, and efficient FAQ assistant suitable for educational purposes, technical interview preparation, and AI learning environments.

---

# ❓ Problem Statement

Students and beginners often struggle to find precise answers to AI and Machine Learning questions because:

- Traditional keyword search requires exact wording.
- Different users ask the same question in different ways.
- Online search results are often lengthy and inconsistent.
- Large Language Models may occasionally hallucinate incorrect information.
- Beginners require quick, trustworthy, and well-structured answers.

Therefore, there is a need for a lightweight intelligent chatbot capable of retrieving reliable answers from a verified knowledge base using semantic similarity techniques.

---

# 💡 Proposed Solution

The proposed solution is an NLP-powered semantic FAQ chatbot that retrieves the most relevant answer by comparing the user's question with a preprocessed knowledge base.

The application performs:

- Text normalization
- Tokenization
- Stop-word removal
- Lemmatization
- TF-IDF vectorization
- Cosine similarity computation
- Confidence score evaluation

Unlike generative AI systems, this chatbot only retrieves verified answers stored in the FAQ dataset, ensuring consistency, transparency, and reliability.

---

# 🎯 Objectives

The primary objectives of this project are:

- Build an intelligent FAQ chatbot for AI and Machine Learning concepts.
- Apply Natural Language Processing techniques for text preprocessing.
- Implement TF-IDF Vectorization for semantic representation.
- Retrieve relevant answers using Cosine Similarity.
- Prevent hallucinated responses through confidence-based retrieval.
- Design a responsive Streamlit user interface.
- Follow modular software engineering practices.
- Demonstrate practical AI implementation for educational purposes.

---

# ✨ Key Features

### 🤖 Intelligent Semantic Search

Understands user intent beyond exact keyword matching.

---

### 🧠 Natural Language Processing

Performs:

- Lowercasing
- Tokenization
- Stop-word Removal
- Lemmatization
- Text Cleaning

---

### 📚 Rich Knowledge Base

- 140+ Frequently Asked Questions
- 28 AI & Machine Learning Categories

---

### 📈 Confidence Score

Displays similarity confidence for every matched answer.

---

### ⚡ Fast Retrieval

Uses optimized TF-IDF vectorization and cosine similarity for efficient search.

---

### 🛡 Hallucination Prevention

Returns only verified FAQ answers rather than generating uncertain responses.

---

### 🎨 Interactive User Interface

Developed using Streamlit with a clean, modern, and responsive layout.

---

### 💻 Modular Codebase

Well-structured architecture following clean coding principles for easy maintenance and scalability.

---

## 📌 Project Status

**Version:** v1.0.0

**Status:** ✅ Stable Release

**Internship:** CodeAlpha Artificial Intelligence Internship

**Project Type:** AI / NLP Web Application

**Domain:** Artificial Intelligence & Machine Learning

---

---

# 🏗️ System Architecture

The following architecture illustrates the complete workflow of the AI & Machine Learning FAQ Chatbot.

```mermaid
graph TD

A[👤 User] --> B[🌐 Streamlit Web Interface]

B --> C[📝 User Question]

C --> D[🧹 Text Preprocessing]

D --> D1[Lowercase]
D1 --> D2[Remove Punctuation]
D2 --> D3[Tokenization]
D3 --> D4[Stopword Removal]
D4 --> D5[Lemmatization]

D5 --> E[📊 TF-IDF Vectorizer]

E --> F[📈 Cosine Similarity Engine]

F --> G[📚 FAQ Dataset]

G --> H{Confidence ≥ 0.40 ?}

H -->|Yes| I[✅ Return Best Answer]

H -->|No| J[⚠️ Fallback Response]

I --> K[💬 Display Answer]

J --> K
```

---

# 🔄 Workflow

```
User Question
      │
      ▼
Text Preprocessing
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Cosine Similarity Calculation
      │
      ▼
Find Highest Matching FAQ
      │
      ▼
Confidence Score Check
      │
      ▼
Display Answer / Fallback Response
```

---

# 📂 Project Structure

```text
AI_FAQ_CHATBOT/
│
├── app.py
├── chatbot.py
├── preprocess.py
├── vectorizer.py
├── similarity.py
├── config.py
├── logger.py
├── utils.py
├── faq.json
│
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── PROJECT_REPORT.md
│
├── assets/
│   ├── banner/
│   │   └── github-banner.png
│   │
│   ├── demo/
│   │   └── demo.gif
│   │
│   ├── diagrams/
│   │   ├── architecture.png
│   │   ├── workflow.png
│   │   └── usecase.png
│   │
│   └── logo.png
│
├── screenshots/
│   ├── home.png
│   ├── chatbot.png
│   ├── categories.png
│   ├── similarity.png
│   └── fallback.png
│
├── docs/
│   └── PORTFOLIO.md
│
├── logs/
│   └── chatbot.log
│
└── tests/
    └── test_chatbot.py
```

---

# 🛠️ Technology Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python 3.9+ |
| Web Framework | Streamlit |
| NLP Library | NLTK |
| Machine Learning | Scikit-learn |
| Vectorization | TF-IDF |
| Similarity Algorithm | Cosine Similarity |
| Numerical Computing | NumPy |
| Data Handling | Pandas |
| Sparse Matrix | SciPy |
| Testing | unittest |
| Logging | logging |

---

# 📦 Python Libraries

| Library | Purpose |
|----------|---------|
| streamlit | Web Interface |
| nltk | Natural Language Processing |
| scikit-learn | Machine Learning Algorithms |
| numpy | Numerical Operations |
| scipy | Sparse Matrix Computation |
| pandas | Data Processing |
| json | FAQ Dataset Handling |
| logging | Application Logging |
| unittest | Automated Testing |

---

# 💻 System Requirements

## Operating System

- Windows 10 / 11
- Ubuntu Linux
- macOS

---

## Python Version

Python 3.9 or above

---

## RAM

Minimum: 4 GB

Recommended: 8 GB

---

## Storage

Minimum 200 MB

---

## Internet

Required only for initial dependency installation.

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Dhonijd12345/CodeAlpha_AI_FAQ_Chatbot
```

---

## 2️⃣ Navigate to Project Folder

```bash
cd AI_FAQ_CHATBOT
```

---

## 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5️⃣ Download NLTK Resources

Run Python:

```python
import nltk

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

---

## 6️⃣ Launch Application

```bash
streamlit run app.py
```

---

The application will start at

```
http://localhost:8501
```

Open this URL in your browser if it doesn't launch automatically.

---

# 🚀 How to Use

1. Launch the application.
2. Open the chatbot interface.
3. Type any AI or Machine Learning question.
4. Press **Enter** or click **Send**.
5. The chatbot preprocesses your question.
6. TF-IDF vectors are generated.
7. Cosine similarity is calculated.
8. The best matching FAQ is identified.
9. If the similarity score meets the confidence threshold, the corresponding answer is displayed.
10. Otherwise, a fallback response is shown.

---

# 🧪 Running Automated Tests

Run all test cases using:

```bash
python -m unittest discover tests
```

or

```bash
pytest
```

(if pytest support is included.)

---

# 📊 Project Statistics

| Metric | Value |
|----------|--------|
| Total FAQs | 140+ |
| Categories | 28 |
| Programming Language | Python |
| NLP Pipeline Steps | 6 |
| Similarity Algorithm | Cosine Similarity |
| Confidence Threshold | 0.40 |
| Web Framework | Streamlit |
| Machine Learning Technique | TF-IDF |
| Dataset Type | JSON |

---

---

# ⚙️ Internal Working

The AI & Machine Learning FAQ Chatbot follows a semantic retrieval pipeline to provide accurate and reliable responses.

---

## Step 1 – User Query

The user enters an Artificial Intelligence or Machine Learning related question through the Streamlit web interface.

Example:

```
What is Deep Learning?
```

---

## Step 2 – Text Preprocessing

The input query is cleaned using Natural Language Processing (NLP).

The preprocessing pipeline performs:

- Convert text to lowercase
- Remove punctuation
- Remove special characters
- Tokenization
- Stop-word removal
- WordNet Lemmatization
- Whitespace normalization

Example:

```
Original:

"What is Deep Learning?"

↓

Processed:

deep learning
```

---

## Step 3 – TF-IDF Vectorization

The cleaned query is transformed into a numerical vector using **Term Frequency–Inverse Document Frequency (TF-IDF)**.

This converts textual information into machine-readable mathematical representations.

---

## Step 4 – Similarity Calculation

The generated query vector is compared with every FAQ question stored in the knowledge base.

The chatbot computes similarity using:

- Cosine Similarity

The highest similarity score is selected.

---

## Step 5 – Confidence Evaluation

The chatbot checks the similarity score.

If

```
Score ≥ 0.40
```

The best matching answer is returned.

Otherwise,

A fallback message is displayed.

Example:

> "Sorry, I couldn't find a relevant answer. Please try rephrasing your question."

---

## Step 6 – Display Response

The final response is rendered inside the Streamlit interface together with confidence information.

---

# 🧠 NLP Pipeline

```
Raw Question
      │
      ▼
Lowercase
      │
      ▼
Remove Punctuation
      │
      ▼
Tokenization
      │
      ▼
Stop-word Removal
      │
      ▼
WordNet Lemmatization
      │
      ▼
Clean Query
      │
      ▼
TF-IDF Vector
      │
      ▼
Cosine Similarity
      │
      ▼
Best Matching FAQ
      │
      ▼
Answer
```

---

# 📸 Application Screenshots

## 🏠 Home Page

![Home](screenshots/home.png)

---

## 💬 Chat Interface

![Chat](screenshots/chatbot.png)

---

## 📚 Category Selection

![Categories](screenshots/categories.png)

---

## 📊 Similarity Score

![Similarity](screenshots/similarity.png)

---

## ⚠️ Fallback Response

![Fallback](screenshots/fallback.png)

---

# 🎥 Project Demonstration

A short demonstration showcasing the chatbot workflow.

<p align="center">

<img src="assets/demo/demo.gif" width="900">

</p>

---

## Demonstration Includes

- Application Startup
- User Question
- NLP Processing
- Semantic Search
- Answer Retrieval
- Confidence Score
- Fallback Response
- Category Filtering

---

# 🌍 Real-World Applications

This chatbot can be applied in various educational and technical environments.

### 🎓 Education

- AI Learning Platform
- Student Self-Learning
- Laboratory Demonstrations
- Classroom Assistance

---

### 💼 Interview Preparation

- AI Interview Questions
- Machine Learning Interview Preparation
- Placement Training
- Technical Assessments

---

### 🏢 Organizations

- Internal Knowledge Base
- Employee FAQ Assistant
- AI Training Portal
- Documentation Search

---

### 📚 Research

- Academic Assistance
- AI Concept Exploration
- Quick Information Retrieval

---

# 📈 Performance Analysis

The chatbot provides efficient semantic retrieval while maintaining low computational cost.

### Advantages

✅ Fast Response Time

✅ Lightweight Architecture

✅ Low Memory Consumption

✅ No GPU Required

✅ Explainable Retrieval

✅ Reliable Answers

✅ Modular Design

✅ Easy Deployment

---

# 📊 Key Performance Metrics

| Parameter | Result |
|-----------|---------|
| Retrieval Method | TF-IDF |
| Similarity Measure | Cosine Similarity |
| FAQ Records | 140+ |
| Categories | 28 |
| Confidence Threshold | 0.40 |
| Language | English |
| Response Type | Semantic Retrieval |
| Processing Speed | Fast |

---

# ✅ Advantages

The project offers several benefits compared to conventional FAQ systems.

- Semantic understanding instead of keyword matching.
- Accurate retrieval using cosine similarity.
- Lightweight architecture.
- No expensive AI model required.
- Transparent decision-making.
- Hallucination-free responses.
- Easy maintenance.
- Beginner-friendly.
- Professional Streamlit interface.
- Expandable dataset.

---

# ⚠️ Limitations

Although the chatbot performs well, a few limitations exist.

- Depends on the FAQ dataset quality.
- Cannot answer completely unseen concepts.
- TF-IDF does not capture deep contextual semantics.
- Internet slang and abbreviations may reduce accuracy.
- English-only dataset in the current version.

These limitations can be addressed through future enhancements.

---

# 🧪 Testing

The project has been tested for:

- NLP preprocessing
- Tokenization
- Stop-word removal
- Lemmatization
- Vectorization
- Similarity scoring
- Category filtering
- Confidence threshold
- Fallback responses
- User interface functionality

---

# 📂 Repository Information

| Property | Value |
|----------|--------|
| Project Name | AI & Machine Learning FAQ Chatbot |
| Domain | Artificial Intelligence |
| Category | NLP |
| Framework | Streamlit |
| Language | Python |
| License | MIT |
| Internship | CodeAlpha |
| Status | Stable |

---

---

# 🚀 Future Scope

Although the current chatbot provides reliable semantic retrieval using TF-IDF and Cosine Similarity, there are numerous opportunities to extend its capabilities.

## Planned Enhancements

### 🤖 Sentence Transformers

Replace TF-IDF with Sentence Transformers (SBERT) for deeper semantic understanding.

Example:

- all-MiniLM-L6-v2
- mpnet-base-v2

---

### 🧠 Large Language Models (LLMs)

Integrate modern AI models such as:

- Google Gemini
- OpenAI GPT
- Llama
- Mistral

to provide conversational responses while preserving FAQ retrieval accuracy.

---

### 📚 Retrieval-Augmented Generation (RAG)

Combine semantic retrieval with LLMs to generate accurate answers grounded in the FAQ knowledge base.

---

### ⚡ Vector Database

Use vector databases for high-speed retrieval.

Examples:

- FAISS
- ChromaDB
- Pinecone
- Weaviate

---

### 🌍 Multilingual Support

Support multiple languages including:

- English
- Tamil
- Hindi
- Telugu
- Malayalam
- Kannada

---

### 🎙 Voice Chatbot

Allow users to ask questions using speech recognition and receive spoken responses using Text-to-Speech.

---

### 📱 Mobile Version

Develop Android and iOS applications for improved accessibility.

---

### ☁ Cloud Deployment

Deploy the application on cloud platforms such as:

- Streamlit Community Cloud
- Render
- Railway
- Azure
- AWS
- Google Cloud

---

# 🎓 Learning Outcomes

This project significantly improved my practical knowledge in:

- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Information Retrieval
- TF-IDF Vectorization
- Cosine Similarity
- Streamlit Development
- Python Programming
- Software Engineering
- Git & GitHub
- Project Documentation
- Testing and Debugging

---

# 💼 Resume Highlights

This project demonstrates experience in:

- Designing intelligent FAQ systems.
- Implementing NLP preprocessing pipelines.
- Building semantic search applications.
- Developing responsive Streamlit applications.
- Applying Machine Learning algorithms.
- Writing modular, maintainable Python code.
- Creating professional GitHub documentation.
- Following open-source development practices.

---

# 🎯 Skills Demonstrated

## Programming

- Python

---

## Artificial Intelligence

- Natural Language Processing
- Information Retrieval
- Semantic Search
- Machine Learning Fundamentals

---

## Libraries & Frameworks

- Streamlit
- NLTK
- Scikit-learn
- NumPy
- Pandas
- SciPy

---

## Software Engineering

- Git
- GitHub
- Logging
- Testing
- Documentation
- Modular Architecture

---

# 🌍 Applications

The AI & Machine Learning FAQ Chatbot can be used in:

### 🎓 Educational Institutions

- AI laboratories
- Computer science departments
- Student learning platforms

---

### 💼 Corporate Organizations

- Employee knowledge base
- Technical documentation portal
- Internal FAQ assistant

---

### 📚 Self Learning

- AI beginners
- Machine Learning enthusiasts
- Technical interview preparation

---

### 🏛 Research

- Academic institutions
- Research centers
- AI workshops

---

# 🏆 CodeAlpha Internship

This project was successfully developed as part of the

**CodeAlpha Artificial Intelligence Internship Program.**

Project Objectives Achieved:

- ✅ NLP Text Processing
- ✅ Machine Learning Implementation
- ✅ Semantic Search
- ✅ Streamlit Web Interface
- ✅ Professional Documentation
- ✅ GitHub Portfolio Project

---

# 🙏 Acknowledgements

I would like to express my sincere gratitude to:

- **CodeAlpha** for providing the internship opportunity.
- **Python Community** for excellent learning resources.
- **Streamlit Team** for the interactive web framework.
- **NLTK Developers** for NLP tools.
- **Scikit-learn Community** for Machine Learning libraries.
- **Open Source Contributors** whose projects made this work possible.

---

# 📊 Repository Information

| Property | Value |
|----------|--------|
| Project | AI & Machine Learning FAQ Chatbot |
| Internship | CodeAlpha Artificial Intelligence Internship |
| Version | v1.0.0 |
| Status | Stable |
| License | MIT |
| Platform | Streamlit |
| Programming Language | Python |
| Domain | Artificial Intelligence |

---

# 👨‍💻 Author

## **Nikile Eines Dhoni J**

**B.Tech – Artificial Intelligence and Data Science**

**Mohamed Sathak Engineering College**

Artificial Intelligence & Machine Learning Enthusiast

---

### 🌐 GitHub

https://github.com/Dhonijd12345

---

### 💼 LinkedIn

https://www.linkedin.com/in/dhoni-j-7b73b92a2

---

# 🤝 Connect With Me

If you have any suggestions, feedback, or collaboration opportunities, feel free to connect with me.

I am always interested in:

- Artificial Intelligence
- Machine Learning
- Deep Learning
- Computer Vision
- NLP
- Python Development
- Open Source Contributions

---

# ⭐ Support the Project

If you found this project useful,

please consider:

⭐ Star this Repository

🍴 Fork this Repository

🐛 Report Issues

💡 Suggest Improvements

🤝 Contribute to the Project

Your support helps improve the project and encourages further development.

---

# 📄 License

This project is licensed under the **MIT License**.

See the **LICENSE** file for complete licensing information.

---

# 📌 Repository Topics

```text
artificial-intelligence
machine-learning
natural-language-processing
nlp
faq-chatbot
chatbot
semantic-search
streamlit
python
scikit-learn
nltk
tfidf
cosine-similarity
information-retrieval
education
codealpha
ai-project
```

---

# ❤️ Final Words

This project demonstrates the practical implementation of **Natural Language Processing**, **Machine Learning**, and **Information Retrieval** techniques to build an intelligent FAQ assistant.

Rather than relying on generative responses, the chatbot retrieves trusted answers from a curated knowledge base, ensuring accuracy, consistency, and transparency.

The project reflects my passion for **Artificial Intelligence**, **Software Engineering**, and **Open Source Development**, while strengthening my understanding of semantic search systems and modern Python application development.

I look forward to expanding this project further by integrating advanced NLP models, Retrieval-Augmented Generation (RAG), and Large Language Models (LLMs).

---

<div align="center">

# ⭐ Thank You for Visiting!

### 🤖 AI & Machine Learning FAQ Chatbot

### Developed with ❤️ by **Nikile Eines Dhoni J**

**B.Tech – Artificial Intelligence and Data Science**

**CodeAlpha Artificial Intelligence Internship Project**

⭐ **If you like this project, don't forget to Star the Repository!**

---

© 2026 Nikile Eines Dhoni J. All Rights Reserved.

</div>