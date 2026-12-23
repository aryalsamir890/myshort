# URL Shortener

A Django REST Framework URL shortener with JWT authentication, QR codes, and click tracking that uses Redis and Celery, packaged with Docker.

**Live demo:** <add link after deploying>

## Features

- Shorten a URL and get a unique 6-character code
- Register and log in with JWT (each user sees only their own links)
- Dashboard to copy, activate/deactivate, and delete your links
- QR code for each short link (generated on the fly)
- Click counting on every redirect
- Redis cache for fast redirect lookups
- Error page for missing or disabled links
- Docker Compose setup (web, Redis, Celery worker, Celery beat)

## Tech stack

Python, Django, Django REST Framework, JWT, Redis, Celery (+ beat), Gunicorn, WhiteNoise, Docker, SQLite

## How click counting works

1. A visitor opens a short link.
2. The redirect view looks up the link in the Redis cache (falls back to the database on a miss).
3. The click is counted with a Redis counter (`incr`), which is very fast.
4. Celery beat triggers a task every 10 seconds that adds the Redis counts to the database and subtracts what it added.
5. If Redis is down, the view falls back to updating the database directly.

The dashboard count can lag by up to about 10 seconds.

## Run locally with Docker

Requires Docker Desktop.

1. Clone the repo:
   ```
   git clone <your repo URL>
   cd <repo folder>
   ```
2. Create your env file:
   
   Open `.env` and set a real `keys`.
   
4. Build and start everything:
   ```
   docker compose up --build
   ```
5. In a second terminal, create the database tables:
   ```
   docker compose exec web python manage.py migrate
   ```
6. Open `http://localhost:8000`, register a user, and shorten a link.

To stop: `docker compose stop`. To remove the containers: `docker compose down`.

## Environment variables
brevo api key
secret key
debug

## Project structure

```
shortner/        Django project (settings, urls, celery.py)
dashboard/       App: models, views, serializers, tasks
Dockerfile
docker-compose.yml
requirements.txt
```

## Notes

- The settings use the hostname `redis` (the Docker service name), so run the project through Docker Compose.
- `db.sqlite3` is not in the repo, so run `migrate` once after cloning.
