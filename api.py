from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.classifier import classify

api = FastAPI()


class Ticket(BaseModel):
    text: str


@api.post("/classify")
def triage(ticket: Ticket):
    try:
        return classify(ticket.text)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
