from flask import Flask, request
from .tasks import send_email_task, log_time_task

app = Flask(__name__)

@app.route('/action')
def action():
    email = request.args.get("sendmail")
    talk = request.args.get("talktome")

    if email:
        send_email_task.delay(email)
        return "Email task submitted!"

    if talk is not None:
        log_time_task.delay()
        return "Time logged!"

    return "Invalid request."
