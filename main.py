from fastapi import FastAPI, Request, BackgroundTasks, HTTPException
import hmac
import hashlib
import os
import json
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
SECRET = os.getenv("WEBHOOK_SECRET", "mysecret123")

def process_event(event_data):
    print("Background processing:", event_data)

@app.post("/webhooks/customer-events")
async def webhook(request: Request, background_tasks: BackgroundTasks):
    body = await request.body()
    signature = request.headers.get("X-Signature")
    if not signature:
        raise HTTPException(status_code=401, detail="Invalid signature")
    expected = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")
    try:
        event_data = json.loads(body)
    except:
        event_data = {"raw": body.decode()}
    background_tasks.add_task(process_event, event_data)
    return {"status": "accepted"}

@app.get("/login")
async def login():
    return {"status": "login"}

@app.get("/callback")
async def callback():
    return {"status": "callback"}