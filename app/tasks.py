from .celery_app import celery
import smtplib
import logging
from datetime import datetime

@celery.task
def send_email_task(to_email):
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("your_email@gmail.com", "your_app_password")
    message = "Subject: Test Email\n\nThis is a test email from Celery."
    server.sendmail("your_email@gmail.com", to_email, message)
    server.quit()

@celery.task
def log_time_task():
    with open("app.log", "a") as f:
        f.write(f"{datetime.now()}\n")
