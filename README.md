# Restora

AI-powered restaurant management SaaS

An intelligent restaurant management platform that simplifies food ordering, streamlines restaurant operations, and helps restaurant owners make smarter business decisions through AI.

Live demo: https://restora-web-k4x1.onrender.com/

## Overview

Restora allows customers to scan a QR code at their table, browse the restaurant menu, customize their orders, and submit orders directly from their smartphones.

Restaurant staff can manage incoming orders, monitor table availability, and oversee restaurant operations through a centralized dashboard.

With planned AI-powered capabilities, Restora aims to go beyond traditional restaurant ordering by introducing intelligent food recommendations, conversational ordering, kitchen assistance, and business analytics.

## Development Demo

The application is a development demo.

### Demo credentials

Reviewers can open the live site and try it.

| Account | Username | Password | What it can do |
| --- | --- | --- | --- |
| Staff | `staff` | `restora` | Change tables and orders on the order board |
| Reviewer | `reviewer` | `readonly` | Look at the order board. Cannot change a table or an order |

Sign in at https://restora-web-k4x1.onrender.com/staff/login/. Guests do not need an account. On the menu, Try demo opens a table.

### Screenshots

The guest menu and the staff order board.

![Guest menu](docs/screenshots/menu.png)

![Staff order board](docs/screenshots/board.png)

## Features

### Guest ordering

- **Table code** — A guest opens a table by scanning that table's code. A table number in the address does not open it. Try demo opens a random table that can take an order.
- **Menu** — Browse Breakfast, Lunch, Coffee, Drinks, Pastries, and For sharing. Each item has a name, description, price in US dollars, photo, and facts for vegetarian, spicy, shrimp paste, and nuts.
- **Order** — Add and remove items before placing. The selection stays in the browser until the guest places it. One item appears on at most one line.
- **Place an order** — The first guest at a table can place the order. That saves it for the table and sets the table to order placed. Other guests at that table can browse only. Staff cannot place an order.
- **Placed order** — The guest can open the order they placed.
- **Call a waiter** — The board shows that the table needs a waiter until staff clear it.
- **Ready for payment** — A guest at a table that is order placed can say they are ready to pay. That is a signal on the board, not a table status.

### Staff board

- **Sign in** — Staff use `staff` / `restora` and can change the board. Reviewers use `reviewer` / `readonly` and can only look.
- **Tables** — Every table shows Table ready, Occupied, or Needs cleaning. An order under that line reads Order received, Order preparing, Order ready, or Order served. A paid completed order does not show Order served.
- **Kitchen** — Orders sit in Received, Preparing, Ready, Completed, and Cancelled. Staff move an order forward, or cancel it while it is still received. Clicking an order opens it. Dragging a ticket does not.
- **Paid** — Marking an order paid stores that on the order and sets the table to needs cleaning.
- **Floor** — The board names tables that need a waiter, are ready for payment, or need cleaning, and orders that are still received.
- **Kitchen note** — Each ticket notes shrimp paste when a line calls for it.
- **Today** — A short report of what sold, what was cancelled, what is still unpaid, and which tables need cleaning.
- **Close** — Staff can replace every table code. The previous codes stop opening a table.

### Ai Server

Ai Server uses the menu that exists. A reply does not invent an item. Without `GROQ_API_KEY`, the menu still works and the assistant says it is not set up.

- **Menu questions** — A guest can ask about the menu. The conversation stays on the page. A question about vegetarian, spicy, shrimp paste, or nuts gets a yes or no from those facts.
- **A meal for the table** — A guest can give a budget, how many people, and limits such as vegetarian or no shrimp paste, including in ordinary language. The reply suggests For sharing dishes that fit, with enough trays, at or under the budget.
- **Finish this order** — Looking at the order already on the page, Ai Server suggests one item that fills a gap: rice for the sharing trays, a drink with food, or food with a drink. The guest who can order gets that item added.
- **One more item** — Adding an item can suggest one other item from the menu.

The floor line, the kitchen note, and today's report are built from the live tables and orders. They do not call Ai Server.

## Technology

| Component | Technology |
| --- | --- |
| Backend | Python 3.12, Django |
| Database | PostgreSQL |
| Sessions | Redis for reads, PostgreSQL for the saved session |
| Ai Server | Groq, through an OpenAI-compatible API |
| Frontend | HTML, CSS, JavaScript |
| Production | Gunicorn, WhiteNoise |

## Layout

```text
restora/
├── apps/
│   ├── ai/
│   ├── menu/
│   ├── tables/
│   ├── orders/
│   └── staff/
├── restora/
├── manage.py
├── requirements.txt
└── README.md
```

## Run locally

Python 3.12, PostgreSQL, and Redis.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`.

```env
SECRET_KEY=a-long-random-string
DEBUG=true
ALLOWED_HOSTS=127.0.0.1
DATABASE_URL=postgres://USER:PASSWORD@127.0.0.1:5432/restora
REDIS_URL=redis://127.0.0.1:6379/0
GROQ_API_KEY=
```

`DEBUG=true` is for local running. The local database is `restora` on `127.0.0.1:5432`. Optional: `MENU_AI_MODEL` (default `llama-3.3-70b-versatile`).

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

### Tests

```bash
python manage.py test
```

## Render

Create a Python web service. Do not use a blueprint. Link a Postgres database and a Key Value instance so Render sets `DATABASE_URL` and `REDIS_URL`.

| Setting | Value |
| --- | --- |
| Build command | `pip install -r requirements.txt` |
| Start command | `python manage.py collectstatic --noinput && python manage.py migrate && gunicorn restora.wsgi:application --bind 0.0.0.0:$PORT` |

Set these in the Render environment:

- `SECRET_KEY` — a long random string, different from the local key
- `DEBUG=false`
- `ALLOWED_HOSTS` — the service hostname, such as `restora-web-k4x1.onrender.com`
- `GROQ_API_KEY` — only if you want Ai Server
- `DATABASE_URL` — from the linked Postgres database. The URL should use SSL.
- `REDIS_URL` — from the linked Key Value instance.

## Roadmap

- [x] Table code ordering
- [x] Menu
- [x] Order and place it for a table
- [x] Staff sign-in and kitchen board
- [x] Table status
- [x] Paid on the order
- [x] Menu questions, a group meal, and finish this order
- [x] Floor line, kitchen note, and today's report
- [ ] Ask the owner about sales in ordinary language
- [ ] Estimate what will sell from past orders
- [ ] Online payment

## Security

- Staff sign in before the board. Guests have no account.
- One guest at a time can place the order for a table.
- Settings come from the environment. `.env` stays off git.
- Ai Server may only add menu items that exist. A guest who cannot order sees the suggestion and does not get it added.
