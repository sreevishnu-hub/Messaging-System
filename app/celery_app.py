from celery import Celery

celery = Celery(
    "tasks",
    broker="amqp://localhost",
    backend="rpc://"
)
