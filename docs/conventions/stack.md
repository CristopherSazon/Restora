# Stack and commands

The stack is the one already in this repository. Adding a framework, a second tool for a job already covered, or a new build step is an ADR, not a silent edit.

## Stack

| Concern | Choice |
| --- | --- |
| Language | Python 3.12 |
| Web | Django 6. Pages are Django templates, HTML, CSS, and JavaScript in the app that owns the page. |
| Database | PostgreSQL. `DATABASE_URL` is required. On Render the URL uses SSL. |
| Sessions | Read from Redis (`REDIS_URL`). The session row is still saved in PostgreSQL. |
| Ai Server | Groq, through an OpenAI-compatible API. `GROQ_API_KEY` is optional. Without it the menu still works. |
| Production | Gunicorn and WhiteNoise. `collectstatic` runs before Gunicorn starts, because WhiteNoise lists `staticfiles/` when the process loads. |
| Secrets | Environment variables. Local source of truth is `.env`, copied from `.env.example`. `.env` is gitignored. |
| Dependencies | `requirements.txt`. |
| Tests | `django.test.TestCase`. Command: `python manage.py test`. GitHub Actions runs that command on every push and pull request, with Postgres 16 and Redis. |
| Deploy | Render, one Python web service. No blueprint. Postgres and Key Value are linked so Render sets `DATABASE_URL` and `REDIS_URL`. |

## Local commands

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
python manage.py test
```

The staff sign-in that can change the board is `staff` / `restora`. The sign-in that can only look is `reviewer` / `readonly`. Both are created by migrations.
