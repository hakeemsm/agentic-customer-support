from fastapi import FastAPI
import uvicorn, asyncio
from backend.customer_agent import handle_customer_request
from backend.bus import subscribe

app = FastAPI()

events = []

def display_handler(event):
    events.append(event)

subscribe("display", display_handler)

@app.post("/call")
async def call_endpoint(request: dict):
    return await handle_customer_request(request)

@app.get("/events")
async def get_events():
    return events

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
