from fastapi import FastAPI
from app.model import generate_text
import time

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/generate")
def generate(prompt: str):
    start = time.time()
    result = generate_text(prompt)
    latency = time.time() - start
    return {
        "output": result,
        "latency": latency
    }
