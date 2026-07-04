from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

API_KEY = "ak_78u9arlsm6ep0kc43hz8asqz"
EMAIL = "24f3000591@ds.study.iitm.ac.in"   # <-- Replace this

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Event(BaseModel):
    user: str
    amount: float
    ts: int


class AnalyticsRequest(BaseModel):
    events: List[Event]


@app.post("/analytics")
def analytics(
    request: AnalyticsRequest,
    x_api_key: str = Header(None)
):
    # Authentication
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    events = request.events

    total_events = len(events)

    unique_users = len({e.user for e in events})

    revenue = 0.0

    positive_totals = {}

    for e in events:
        if e.amount > 0:
            revenue += e.amount
            positive_totals[e.user] = positive_totals.get(e.user, 0) + e.amount

    if positive_totals:
        top_user = max(positive_totals, key=positive_totals.get)
    else:
        top_user = ""

    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user
    }
