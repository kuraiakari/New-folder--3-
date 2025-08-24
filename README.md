# run celery worker

## celery -A app.celery worker --loglevel=info --pool=solo

# run celery beat

## celery -A app.celery beat --loglevel=info

# run project

## flask run --port=5000
