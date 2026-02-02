import os, pika
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

RABBIT_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
QUEUE_NAME = "user_activity_events"

class UserActivityEvent(BaseModel):
    user_id: int
    event_type: str
    timestamp: datetime
    metadata: dict

def get_channel():
    credentials = pika.PlainCredentials("guest", "guest")
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=RABBIT_HOST,
            credentials=credentials
        )
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    return connection, channel


@app.post("/api/v1/events/track", status_code=202)
def track_event(event: UserActivityEvent):
    try:
        connection, channel = get_channel()
        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=event.json()
        )
        connection.close()
        return {"status": "accepted"}
    except Exception:
        raise HTTPException(500, "Failed to publish event")

@app.get("/health")
def health():
    return {"status": "ok"}
