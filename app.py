from fastapi import FastAPI
from pydantic import BaseModel
from agent import answer_question
from helper import ingest_files
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # allow all origins
    allow_credentials=True,
    allow_methods=["*"],     # GET, POST, etc.
    allow_headers=["*"],

)
# ingest files once at startup
# ingest_files()

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Question):
    answer = answer_question(q.question)
    return {"answer": answer}
