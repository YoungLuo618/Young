from fastapi import FastAPI
from pydantic import BaseModel
from app.bigram_model import BigramModel

app = FastAPI(title="Bigram Text Generator")

corpus = [
    "The Count of Monte Cristo is a novel written by Alexandre Dumas.",
    "This is another example sentence.",
    "We are generating text based on bigram probabilities.",
    "Bigram models are simple but effective."
]

bigram_model = BigramModel(corpus)

class TextGenerationRequest(BaseModel):
    start_word: str
    length: int = 10

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI with UV!"}

@app.post("/generate")
def generate_text(req: TextGenerationRequest):
    return {"generated_text": bigram_model.generate_text(req.start_word, req.length)}

