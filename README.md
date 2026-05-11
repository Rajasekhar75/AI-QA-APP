# 🤖 AI Q&A Assistant

## Overview

This project is a simple AI-powered Question & Answer system that allows users to input a question and receive a relevant response using a Large Language Model (LLM).

The application is built using:

* **FastAPI** for backend API
* **Streamlit** for frontend UI
* **Groq LLM API** for generating responses

---

## Features

* User-friendly chat interface
* Real-time AI-generated answers
* Clean API-based architecture
* Error handling and response validation
* Modular and scalable code structure

---

## Architecture

User (Streamlit UI)
⬇
FastAPI Backend (`/ask`)
⬇
LLM (Groq API)
⬇
Response returned to UI

---

## Project Structure

```
ai-qa-app/
│
├── app.py                  # FastAPI application
├── streamlit_app.py        # Streamlit UI
│
├── llm/
│   └── model.py            # LLM integration
│
├── utils/
│   └── prompt.py           # Prompt engineering
│
├── requirements.txt
├── .env
└── README.md
```

---

## Setup Instructions

### 1️. Clone the Repository

```
git clone <repo-url>
cd ai-qa-app
```

### 2️. Create Virtual Environment

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3️. Install Dependencies

```
pip install -r requirements.txt
```

### 4️. Add Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶ Running the Application

### Start FastAPI Backend

```
uvicorn app:app --reload
```

### Start Streamlit UI

```
streamlit run streamlit_app.py
```

---

## API Endpoint

### POST `/ask`

**Request:**

```json
{
  "query": "What is AI?"
}
```

**Response:**

```json
{
  "answer": "Artificial Intelligence (AI) refers to..."
}
```

---

## Prompt Design

A structured system prompt is used to:

* Ensure concise and accurate answers
* Avoid hallucinations
* Maintain professional tone
* Improve response consistency

---

## Error Handling

* API failures handled gracefully
* Invalid responses are logged and displayed
* Backend exceptions are captured and returned safely

---

## Future Improvements

* Add conversation memory
* Implement Retrieval-Augmented Generation (RAG)
* Add response streaming
* Deploy on cloud (Render / AWS / GCP)

---

## Author

Rajasekhar Reddy Sirivella
