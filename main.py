from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_agent

app = FastAPI()


class Question(BaseModel):
    text: str


@app.post("/agent/ask")
def ask(question: Question):
    answer = run_agent(question.text)
    return {"answer": answer}