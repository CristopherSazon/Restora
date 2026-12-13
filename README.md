# Restora

A cafe menu. Guests browse the menu, scan a table, and place an order. Staff watch the tables and move orders through the kitchen.

## Run locally

Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. Set `SECRET_KEY` to a long random string. `DEBUG=true` is for local running. Set `DATABASE_URL` to a Postgres database. The local database is `restora` on `127.0.0.1:5432`. Set `REDIS_URL` to a Redis server. The local example is `redis://127.0.0.1:6379/0`. Sessions are read from Redis and still saved in Postgres. Set `GROQ_API_KEY` for Ai Server. Without it, the menu still works and the assistant says it is not set up. Optional: `MENU_AI_MODEL` (default `llama-3.3-70b-versatile`).

```bash
python manage.py migrate
python manage.py runserver
```

## Tests

```bash
python manage.py test
```

## Render

Create a Python web service. Do not use a blueprint.

| Setting | Value |
| --- | --- |
| Build command | `pip install -r requirements.txt` |
| Start command | `python manage.py collectstatic --noinput && python manage.py migrate && gunicorn restora.wsgi:application --bind 0.0.0.0:$PORT` |

Set these in the Render environment:

- `SECRET_KEY` — a long random string, different from your local key
- `DEBUG=false`
- `ALLOWED_HOSTS` — the service hostname, such as `restora-web-k4x1.onrender.com`
- `GROQ_API_KEY` — only if you want Ai Server
- `DATABASE_URL` — from a Render Postgres database linked to the service. Render sets this when the database is connected. The URL should use SSL.
- `REDIS_URL` — from a Render Key Value instance linked to the service. Render sets this when the instance is connected.
