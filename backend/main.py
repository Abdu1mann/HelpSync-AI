from fastapi import FastAPI

app = FastAPI(title="HelpSync AI")

@app.get("/")
def home():
    return {"message": "HelpSync AI backend is running"}
