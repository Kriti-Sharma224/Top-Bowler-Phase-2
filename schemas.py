from pydantic import BaseModel
from typing import List, Optional


class BallEvent(BaseModel):
    bowler_id: str
    runs_off_bat: int
    extras: int
    is_legal_delivery: bool
    is_wicket: bool
    wicket_type: Optional[str] = None


class MatchInput(BaseModel):
    events: List[BallEvent]