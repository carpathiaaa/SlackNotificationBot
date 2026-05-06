# Pareto Form to Slack Notification PoC

A working proof-of-concept showing form submissions on a website triggering
formatted Slack notifications, end-to-end. Three forms, three Supabase tables,
three Slack channels.

## Architecture

```
HTML form  --(supabase-js insert)-->  Supabase Postgres
                                            |
                                      DB Webhook (INSERT)
                                            |
                                            v
Slack channel  <--(incoming webhook)--  FastAPI handler  <-- ngrok tunnel
```

Three independent flows, one per form, sharing one handler service. The handler
routes by URL path (`/webhook/customers`, `/webhook/experts`,
`/webhook/participants`) and posts to the corresponding Slack incoming webhook.

## Prerequisites

- Python 3.11 or newer
- A personal Supabase project (free tier is fine)
- A Slack workspace where you can install apps
- ngrok (free tier is fine), authenticated with `ngrok config add-authtoken <token>`

## One-time setup

1. **Clone and install backend deps**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
   ```

2. **Create the database tables**

   In your Supabase project, open the SQL editor and run the contents of
   [supabase/schema.sql](supabase/schema.sql). This creates the three tables
   (`customers`, `experts`, `participants`) and the RLS policies that allow the
   anon key to insert rows.

3. **Create three Slack channels and incoming webhooks**

   Create the channels:
   - `#new-customer-leads`
   - `#new-experts`
   - `#new-participants`

   At [api.slack.com/apps](https://api.slack.com/apps), create a new app, enable
   Incoming Webhooks, and add three webhooks (one per channel). Copy each URL.

4. **Fill in `.env`**

   ```powershell
   Copy-Item .env.example .env
   ```

   Then edit `.env` with:
   - Your Supabase project URL and anon key (from Supabase **Settings -> API**)
   - The three Slack webhook URLs from step 3
   - A randomly generated shared secret. Generate one with:
     ```powershell
     .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(32))"
     ```

5. **Configure Supabase Database Webhooks**

   See [supabase/webhooks.md](supabase/webhooks.md) for step-by-step dashboard
   instructions. You will create three webhooks, one per table, all pointing at
   your local backend through ngrok.

## Running locally

You need three things running, in this order:

1. **The backend** (terminal 1):

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --port 8000
   ```

2. **The ngrok tunnel** (terminal 2):

   ```powershell
   ngrok http 8000
   ```

   Copy the public HTTPS URL it prints. On the free tier this URL changes every
   restart — if you restart ngrok, update the three Supabase webhooks with the
   new URL (see [supabase/webhooks.md](supabase/webhooks.md)).

3. **The frontend** (terminal 3):

   ```powershell
   cd frontend
   ..\.venv\Scripts\python.exe -m http.server 5500
   ```

   Open [http://localhost:5500/index.html](http://localhost:5500/index.html).

## Project layout

```
backend/
  main.py          FastAPI app + 3 routes
  slack.py         Slack message posting (httpx)
  config.py        Env loading + validation
  models.py        Pydantic models for the 3 webhook payloads
  requirements.txt
frontend/
  index.html       Landing page
  customers.html   AI company early-access form
  experts.html     Expert network form
  participants.html  Research participants form
  shared.js        Supabase client + form submit helper
  shared.css       Minimal shared styling
supabase/
  schema.sql       Table + RLS policy DDL
.env.example       Template for the env vars the backend requires
```
