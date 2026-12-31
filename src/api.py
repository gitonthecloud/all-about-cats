""" Web API for the app. Usage: uvicorn api:app --reload """

from datetime import datetime

from fastapi import FastAPI
from pydantic import BaseModel, Field

import qa

app = FastAPI(title="Cat Agent")


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class Reply(BaseModel):
    id: str
    time: datetime
    question: str
    answer: str | None = None      # absent if the run failed
    tools: list[str] = []
    requests: int | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    seconds: float
    error: str | None = None       # only present on failure


@app.post("/ask", response_model=Reply)
def ask(body: Question):
    ans = qa.ask(body.question)
    return Reply(**ans)  # use ** to unpack the dict

