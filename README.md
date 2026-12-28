# University Equipment Inventory

A Flask web app for tracking university equipment and inventory assignments. Staff can browse stock, record issued items, and maintain lookup tables from a dashboard backed by SQLite and a JSON REST API.

## Features

- Flask dashboard for inventory records, issued items, and admin lookup tables
- SQLite storage with a sample database so the app runs locally out of the box
- REST APIs for inventory, issued items, item types, parameters, and categories
- Swagger UI for exploring and trying the API
- Optional HEMIS integration for looking up staff and departments when credentials are configured

## Tech stack

- **Backend:** Python 3.10+, Flask, Flask-CORS, Gunicorn
- **Database:** SQLite
- **API docs:** flask-swagger-ui (OpenAPI spec in `frontend/static/swagger.json`)
- **Frontend:** Jinja templates, Bootstrap 4, jQuery, DataTables, SweetAlert2 (loaded from CDN)

## Project structure

```text
.
├── app.py                      # Flask application entry point
├── requirements.txt
├── db.sqlite3                  # Sample SQLite database (fictional demo data)
├── db/                         # Database connection helpers
├── routes/                     # Page and REST API blueprints
├── swagger_config/             # Swagger UI setup
├── hemis_calls.py              # Optional HEMIS API client
├── frontend/
│   ├── templates/              # Dashboard pages
│   └── static/                 # App CSS, JS, images, and OpenAPI spec
├── Procfile                    # Gunicorn process definition
└── LICENSE
```

## Local setup

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/azizbekfayzullayev/university-equipment-inventory.git
cd university-equipment-inventory
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Then open:

- [http://127.0.0.1:5000/](http://127.0.0.1:5000/) — main inventory dashboard
- [http://127.0.0.1:5000/yuk](http://127.0.0.1:5000/yuk) — issued-items dashboard
- [http://127.0.0.1:5000/admin](http://127.0.0.1:5000/admin) — admin lookup tables
- [http://127.0.0.1:5000/swagger](http://127.0.0.1:5000/swagger) — Swagger UI

This public demo does not require login. The current user is taken from the first row of the sample `users` table.

### Environment variables

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Flask secret key. Defaults to a development value if unset. |
| `HEMIS_URL` | Base URL for the optional HEMIS API. |
| `API_TOKEN` | Bearer token for HEMIS API requests. |

HEMIS endpoints return `503` until `HEMIS_URL` and `API_TOKEN` are set. The dashboards still work without them.

## API overview

| Method | Path | Description |
| --- | --- | --- |
| `GET` / `POST` | `/api/main_yuk` | List or create inventory records |
| `GET` / `PUT` / `DELETE` | `/api/main_yuk/<id>` | Read, update, or delete one inventory record |
| `GET` / `POST` | `/api/yuk_berilgan` | List or create issued-item records |
| `GET` / `POST` | `/api/yuk_turi` | List or create item types |
| `GET` / `POST` | `/api/parametr` | List or create parameters |
| `GET` / `POST` | `/api/texnika` | List or create categories |
| `GET` | `/api/hemis_user` | Optional HEMIS staff lookup |

Full request and response details are available in Swagger UI at `/swagger`.

## Screenshots

Add screenshots here after capturing the running app:

| Page | Preview |
| --- | --- |
| Main dashboard | `docs/screenshots/dashboard.png` |
| Issued items | `docs/screenshots/issued-items.png` |
| Admin panel | `docs/screenshots/admin.png` |
| Swagger UI | `docs/screenshots/swagger.png` |

## Deploying

The included `Procfile` starts the app with Gunicorn:

```text
web: gunicorn app:app
```

Any host that supports Python, Gunicorn, and a Procfile can run this project.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
