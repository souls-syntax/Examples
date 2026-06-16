from fastapi import FastAPI, BackgroundTasks
from celery import Celery
import smtplib
from email.message import EmailMessage
import os

app = FastAPI()

# --- Celery setup ---
# broker = where tasks are queued (redis here, can also use rabbitmq)
# backend = where results are stored
celery = Celery(
    "worker",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0"),
)

celery.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
)


# --- Celery task ---
# heavy/slow work goes here, runs in a separate worker process
@celery.task
def send_email_task(to: str, subject: str, body: str):
    msg = EmailMessage()
    msg["From"] = os.getenv("SMTP_FROM")
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(
        os.getenv("SMTP_HOST"), int(os.getenv("SMTP_PORT", 587))
    ) as server:
        server.starttls()
        server.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASSWORD"))
        server.send_message(msg)


# --- FastAPI BackgroundTasks (lightweight alternative to celery) ---
# good for quick fire-and-forget tasks that don't need retries or monitoring
def send_email_background(to: str, subject: str, body: str):
    # same logic as above but runs in the same process as fastapi
    # dies if the server restarts mid-task, no retry mechanism
    pass


# --- Routes ---
@app.post("/notify/celery")
def notify_with_celery(to: str, subject: str, body: str):
    send_email_task.delay(to, subject, body)
    # .delay() queues the task, returns immediately
    # worker picks it up asynchronously
    return {"status": "queued"}


@app.post("/notify/background")
def notify_with_background(to: str, subject: str, body: str, bg: BackgroundTasks):
    bg.add_task(send_email_background, to, subject, body)
    # runs after response is sent, still in same process
    return {"status": "queued"}


# --- To run celery worker ---
# celery -A main.celery worker --loglevel=info
# run this separately from your fastapi server
