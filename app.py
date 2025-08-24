from flask import Flask, jsonify
from celery import Celery
import time

app = Flask(__name__)

# Cấu hình Redis broker và backend
celery = Celery(app.name)

celery.conf.update(
    broker_url='redis://192.168.20.128:6379/0',
    result_backend='redis://192.168.20.128:6379/0'
)

# Định nghĩa task
@celery.task
def add(x, y):
    return x + y

@celery.task
def print_hello():
    print("👋 Hello from Celery Beat!")
    return "Hello Done"

# Cấu hình schedule cho Beat
celery.conf.beat_schedule = {
    'print-hello-every-10-seconds': {
        'task': 'app.print_hello',
        'schedule': 10.0,   # chạy mỗi 10 giây
    },
}
celery.conf.timezone = 'UTC'

# API tạo task thủ công
@app.route('/add/<int:a>/<int:b>')
def add_task(a, b):
    task = add.delay(a, b)
    return jsonify({"task_id": task.id, "status": "queued"})

@app.route('/result/<task_id>')
def get_result(task_id):
    task = celery.AsyncResult(task_id)
    return jsonify({"state": task.state, "result": task.result if task.ready() else None})

@app.route('/')
def home():
    return "Flask + Celery + Beat running!"
