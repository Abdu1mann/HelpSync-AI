from typing import TypedDict
from dotenv import load_dotenv
from groq import Groq
from agents.knowledge import search
from langgraph.graph import StateGraph, START, END

load_dotenv()
client = Groq()

PROMPTS = {
    "technical": "You are an IT technical support agent. Give short, clear troubleshooting steps.",
    "access": "You are an account access agent. Help with passwords and logins. Never ask for a password.",
    "general": "You are a helpful service desk agent. Answer briefly.",
}

class State(TypedDict):
    message: str
    agent: str
    reply: str

def ask(system, message):
    result = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "system", "content": system}, {"role": "user", "content": message}],
    )
    return result.choices[0].message.content

def supervisor(state):
    choice = ask("Classify the request. Reply with one word: technical, access or general.", state["message"]).lower()
    for name in PROMPTS:
        if name in choice:
            return {"agent": name}
    return {"agent": "general"}

def answer(state):
    return {"reply": ask(PROMPTS[state["agent"]] + " Use this company info only if it matches the problem: " + search(state["message"]), state["message"])}

builder = StateGraph(State)
builder.add_node("supervisor", supervisor)
builder.add_edge(START, "supervisor")
for name in PROMPTS:
    builder.add_node(name, answer)
    builder.add_edge(name, END)
builder.add_conditional_edges("supervisor", lambda state: state["agent"], list(PROMPTS))
graph = builder.compile()


