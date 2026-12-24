# Project Summary

## 1. Core resource

Inventory Lending Tracker is a Flask API for tracking items loaned to people: what was lent, who borrowed it, when it went out, and whether it came back. The intended core resource is a loan record. The loan and inventory workflows are not implemented yet; the only active endpoint is currently `GET /health`.

## 2. Models and relationships

### Implemented

- `User` is defined in `lending_tracker/user_app/model.py` and maps to the `users` table.
- It has an integer primary key, a unique required username, a required `password_hash`, and a `created_at` timestamp set by the database.
- `migrations/versions/20261224_01_create_users.py` creates and drops this table. The model is imported during app creation so its metadata is available to Flask-Migrate/Alembic.

### Not implemented yet

- There is no loan or inventory model in the tracked Python files.
- There are no model relationships yet. A likely future relationship is one user to many loans, once ownership and borrower semantics are decided; that relationship does not exist in the current schema.

## 3. How authentication is supposed to work so far

The current direction appears to be username/password accounts with JWT authentication:

1. Registration creates a user and stores a password hash in `users.password_hash`.
2. Login checks the submitted password against that hash.
3. A successful login issues a signed JWT using the configured `JWT_SECRET`.
4. Protected loan routes would validate the token and use its user identity to scope access.

Only the storage and configuration groundwork exists. `lending_tracker/config.py` requires `JWT_SECRET`, and `PyJWT` is in `requirements.txt`, but password hashing, token creation/validation, and protected-route logic are not implemented. `lending_tracker/user_app/auth_app.py` currently defines a placeholder `GET /register` response; it does not register accounts or log users in.

## 4. Where files and routes live

- `lending_tracker/__init__.py` — `create_app()`, extension setup, and blueprint registration. Currently registers only the health blueprint and imports `User` for model discovery.
- `lending_tracker/extensions.py` — shared SQLAlchemy `db` and Flask-Migrate `migrate` objects.
- `lending_tracker/config.py` — development, testing, and production configuration; development falls back to SQLite `dev.db`.
- `lending_tracker/user_app/model.py` — `User` model.
- `lending_tracker/user_app/auth_app.py` — placeholder `/register` route on the `users` blueprint. This blueprint is not yet registered by `create_app()`.
- `lending_tracker/loan_app/loan_app.py` — placeholder `/loans` route on the `loans` blueprint. This blueprint is not yet registered, and there is no loan model.
- `lending_tracker/health/__init__.py` — registered `GET /health` route.
- `migrations/` — Alembic setup; `migrations/versions/20261224_01_create_users.py` contains the users-table migration.
- `wsgi.py` — creates the WSGI app by calling `create_app()`.

## 5. Suggested next step

Implement registration and login end to end: make registration accept credentials, hash passwords before storing them, add login password verification and JWT issuance, then register the users blueprint in `create_app()`. After that, add a token-protected loan endpoint and define the loan model and its relationship to users based on who owns and borrows items.
