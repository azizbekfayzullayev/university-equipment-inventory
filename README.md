## storage-site (public version)

This is the public, GitHub-friendly version of the `storage-site` Flask app.
All organization-specific OAuth/authentication has been removed, but the UI pages and APIs remain functional.

### Features

- Web UI pages:
  - `/` – main dashboard (`main.html`) for managing `main_yuk`
  - `/yuk` – yuk dashboard (`yuk_berilgan.html`)
  - `/admin` – admin page (`admin_page.html`)
- JSON APIs for:
  - `main_yuk`, `yuk_berilgan`
  - `yuk_turi`, `parametr`, `texnika`
  - HEMIS-related helper endpoints (optional; require external HEMIS API)
- Swagger UI at `/swagger`

### Authentication model (public version)

In this public version there is **no login**:

- `auth_middleware` is a **no-op** – all routes are accessible without sessions/tokens.
- `user_func.get_userInfo()`:
  - Reads the **first row** from the `users` table.
  - Uses that as the “current user”, splitting the `name` field into `firstname` and `surname`.
  - Falls back to a demo user (`Demo User`) if no users exist or on error.

This keeps all templates (e.g. `Hello {{ user_info.firstname }}`) working without OAuth.

### Requirements

Python 3.10+ recommended.

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment variables

Create a `.env` file in the project root if you want to override defaults or use HEMIS APIs.

Common variables:

- `SECRET_KEY` – Flask secret key (optional; default: `dev-secret-change-me`)
- `HEMIS_URL` – base URL for your HEMIS API (required for HEMIS-related endpoints)
- `API_TOKEN` – bearer token for HEMIS API requests

The sample `db.sqlite3` and `users` table are included so the app works out-of-the-box.

### Running locally

From the project root:

```bash
cd storage-site
python app.py
```

Then open:

- `http://127.0.0.1:5000/` – main dashboard
- `http://127.0.0.1:5000/yuk` – yuk dashboard
- `http://127.0.0.1:5000/admin` – admin page
- `http://127.0.0.1:5000/swagger` – Swagger UI

### Deploying (Gunicorn/Procfile)

The provided `Procfile` is configured for Gunicorn:

```text
web: gunicorn app:app
```

You can deploy to any platform that supports a standard Python + Gunicorn + Procfile setup.

