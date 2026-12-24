<div align="center">

# 🤖 HelpSync AI

### Your service desk that never takes a tea break ☕

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688)
![LangGraph](https://img.shields.io/badge/LangGraph-multi--agent-purple)
![Streamlit](https://img.shields.io/badge/Streamlit-frontend-FF4B4B)

### 🚀 [Try the live demo](https://helpsync-frontend.onrender.com)

*Free hosting naps when idle. [Wake the backend](https://helpsync-backend-l923.onrender.com) first.*

</div>

---

## 💡 What it does

Type your IT problem. A **supervisor agent** reads it, picks the right specialist, checks the company notes and replies. Technical and access issues get a ticket automatically.

## 🧠 How it works

```mermaid
flowchart LR
    A[🙋 You ask] --> B{🧭 Supervisor}
    B --> C[🔧 Technical]
    B --> D[🔐 Access]
    B --> E[💬 General]
    C --> F[📚 Knowledge search]
    D --> F
    E --> F
    F --> G[✅ Reply]
    C --> H[🎫 Ticket]
    D --> H
```

## ✨ Features

- 🧭 Smart routing with LangGraph
- 📚 Knowledge search with ChromaDB (sample company notes)
- 🎫 Automatic tickets, closable from the sidebar
- 💬 Simple chat screen

## 🛠️ Built with

| Part | Tool |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Agents | LangGraph |
| AI model | GPT-OSS 20B on Groq |
| Knowledge | ChromaDB |
| Tickets | SQLite |

## ⚙️ Run it on Windows

```
git clone https://github.com/Abdu1mann/HelpSync-AI.git
cd HelpSync-AI
py -3.13 -m venv venv
venv\Scripts\activate
pip install -r backend\requirements.txt -r frontend\requirements.txt
```

Create a `.env` file containing `GROQ_API_KEY=your_key`.

**Terminal 1**
```
cd backend
python -m uvicorn main:app --reload
```

**Terminal 2** (with venv activated)
```
streamlit run frontend\app.py
```

## 👥 Authors

**Shaikh Abdul Mannaan** and **Shiv Prakash**
