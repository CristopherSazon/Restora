# Restora

A cafe menu. Guests browse the menu, scan a table, and place an order. Staff watch the tables and move orders through the kitchen.

## Run locally

Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

Migrations seed the menu, tables 1–12, and a staff account:

- Sign in at http://127.0.0.1:8000/staff/login/
- Username `staff`
- Password `restora`

Copy `.env.example` to `.env`. Set `SECRET_KEY` to a long random string. `DEBUG=true` is for local running. Set `GROQ_API_KEY` for Ai Server. Without it, the menu still works and the assistant says it is not set up. Optional: `MENU_AI_MODEL` (default `llama-3.3-70b-versatile`).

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

The database is SQLite. On Render the filesystem is ephemeral unless you attach a disk, so orders and table changes are lost when the service restarts.
