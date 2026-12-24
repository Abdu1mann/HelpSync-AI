from dotenv import load_dotenv
from fastapi import FastAPI
from groq import Groq
from pydantic import BaseModel

load_dotenv()
client = Groq()
app = FastAPI(title="HelpSync AI")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "HelpSync AI backend is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    reply = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": request.message}],
    )
    return {"reply": reply.choices[0].message.content}
