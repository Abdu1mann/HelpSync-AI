# HelpSync AI

A multi-agent service desk chatbot.

## Features
- A LangGraph supervisor routes questions to technical, access or general agents
- Knowledge search with ChromaDB (sample company notes)
- Automatic tickets for technical and access issues (SQLite)
- Streamlit chat screen with a ticket list

## Tech stack
Python 3.13, FastAPI, LangGraph, Groq, ChromaDB, SQLite, Streamlit

## Setup (Windows)
```
git clone https://github.com/Abdu1mann/HelpSync-AI.git
cd HelpSync-AI
py -3.13 -m venv venv
venv\Scripts\activate
pip install -r backend\requirements.txt -r frontend\requirements.txt
```

Create a `.env` file containing `GROQ_API_KEY=your_key`.

## Run
Terminal 1:
```
cd backend
python -m uvicorn main:app --reload
```

Terminal 2 (with venv activated):
```
streamlit run frontend\app.py
```

## Authors
Shaikh Abdul Mannaan and Shiv Prakash

## Live demo
https://helpsync-frontend.onrender.com
