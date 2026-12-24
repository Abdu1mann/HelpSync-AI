from fastapi import FastAPI
from pydantic import BaseModel
from agents.graph import graph
from api.tickets import create_ticket, list_tickets, close_ticket

app = FastAPI(title="HelpSync AI")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "HelpSync AI backend is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    result = graph.invoke({"message": request.message})
    ticket_id = None
    if result["agent"] in ("technical", "access"):
        ticket_id = create_ticket(request.message, result["agent"])
    return {"agent": result["agent"], "reply": result["reply"], "ticket_id": ticket_id}

@app.get("/tickets")
def tickets():
    return list_tickets()

@app.post("/tickets/{ticket_id}/close")
def close(ticket_id: int):
    close_ticket(ticket_id)
    return {"closed": ticket_id}
