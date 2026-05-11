from fastapi import FastAPI
from pydantic import BaseModel
from llm.model import get_answer

app = FastAPI()

class Question(BaseModel):
    query: str

@app.post("/ask")
def ask_question(q: Question):
    if not q.query.strip():
        return {"answer": "Please provide a valid question."}
    
    response = get_answer(q.query)
    return {"answer": response}
