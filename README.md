# Tasky API

Tasky is a small task management REST API for teams. It supports users, tasks, searching, and "soft delete".

This repo is intentionally lightweight and should be easy to run locally.

## Quickstart

1) Create a venv (Python 3.12 recommended)

```bash
python -m venv .venv
source .venv/bin/activate
```

2) Install deps

```bash
pip install -r requirements.txt
```

3) Run the API

```bash
flask --app src.app run --port 8000
```

API should now be on http://localhost:8000

## Auth

Tasky uses JWT auth. Pass `Authorization: Bearer <token>`.

You can disable auth by setting `AUTH_DISABLED=true`.

## Endpoints

- `POST /users` -> create user
- `GET /users` -> list users
- `POST /tasks` -> create task (requires `userId`)
- `GET /tasks` -> list tasks (supports `page` + `limit`)
- `POST /tasks/{id}/complete` -> mark complete
- `GET /tasks/search?q=...` -> search tasks (fuzzy)

## Data persistence

Set `PERSIST=1` and it will write data to `./data/db.json`.

## Notes

- Logs should indicate when data is persisted.
- Soft delete is enabled by default.
