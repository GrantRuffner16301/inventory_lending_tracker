# Inventory Lending Tracker

Inventory Lending Tracker is a small Flask API for keeping track of items you lend to other people. The intended record is the basic who, what, and when of a loan, including whether the item has been returned.

## What works so far

The project currently provides the Flask application setup and one endpoint:

- `GET /health` returns a JSON response indicating that the API is running, along with the configured environment name.
- The app factory supports `development`, `testing`, and `production` configurations.
- Flask-SQLAlchemy and Flask-Migrate are initialized for database work.

Loan and inventory routes and data models are not implemented yet. `lending_tracker.auth_guard.require_auth` validates an HS256 Bearer JWT, checks its expiration, and stores the integer subject in `flask.g.user_id` before calling a protected view. The lending description above is the app's goal; the current API does not yet record or manage loans.

## Database & migrations
Flask‑SQLAlchemy and Flask‑Migrate are initialized for future database work. At this stage of the course there are no models or migration files yet, so you don’t need to run any migration commands after cloning.

## Requirements

- Python 3
- A `JWT_SECRET` value in a `.env` file at the project root. Configuration currently requires this value even though authentication has not been implemented.
- `DATABASE_URL` for testing and production. Development uses SQLite at `dev.db` if `DATABASE_URL` is unset.

## Run locally

Create and activate a virtual environment, install dependencies, and create a root-level `.env` file:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Example `.env` for development:

```dotenv
JWT_SECRET=replace-with-a-local-secret
APP_ENV_NAME=development
# Optional; defaults to SQLite at dev.db
# DATABASE_URL=sqlite:///dev.db
```

Start the development server:
```sh
python wsgi.py
```

The server runs with Flask debug mode enabled. Check the health endpoint at `http://127.0.0.1:5000/health`. A successful response looks like:

```json
{
  "status": "ok",
  "env": "development",
  "message": "Lending Tracker API is running successfully."
}
```

## Configuration

`create_app()` accepts one of `development`, `testing`, or `production`; it defaults to `development`. The `APP_ENV_NAME` setting is returned by the health endpoint and defaults to `unknown-env`.

Testing and production require `DATABASE_URL` to be set. Development uses `sqlite:///dev.db` when it is not set. SQLAlchemy tracking of object changes is disabled.

## Project layout

```text
.
├── lending_tracker/
│   ├── __init__.py       # Application factory and extension setup
│   ├── config.py         # Environment-specific configuration
│   ├── extensions.py     # SQLAlchemy and migration extensions
│   └── health/           # Health endpoint blueprint
├── requirements.txt
└── wsgi.py               # Application entry point
```
