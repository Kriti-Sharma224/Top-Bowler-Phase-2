from fastapi import FastAPI
from schemas import MatchInput
from services import get_top_bowler

app = FastAPI(title="Khel AI Top Bowler API V2")


@app.get("/")
def home():
    return {"message": "Top Bowler API is running"}


@app.post("/bowler/top")
def top_bowler(payload: MatchInput):
    return get_top_bowler(payload)