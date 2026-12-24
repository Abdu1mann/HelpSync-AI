from fastapi import FastAPI
from pydantic import BaseModel
from agents.graph import graph

app = FastAPI(title="HelpSync AI")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "HelpSync AI backend is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    result = graph.invoke({"message": request.message})
    return {"agent": result["agent"], "reply": result["reply"]}
