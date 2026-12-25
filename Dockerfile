FROM  python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate && python manage.py collectstatic --noinput && (celery -A shortner worker --beat -l info --pool=solo -s /tmp/celerybeat-schedule &) && exec gunicorn shortner.wsgi:application --bind 0.0.0.0:${PORT:-8000}"]