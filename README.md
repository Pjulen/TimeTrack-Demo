# TimeTrack

A time-tracking app with a Basque-language interface. It combines an Ionic and Angular client with a Django REST API for clocking in and out, viewing entries and exporting PDF reports.

| Component | What it does |
| --- | --- |
| [Ionic + Angular](src/app) | Registration, sign-in, location-aware clock-ins and reports |
| [Django REST Framework](timetrack_backend/core) | JWT authentication, time entries, date-range reports and PDF exports |
| [SQLite](timetrack_backend) | Local storage created by Django migrations |

## Run locally

Use Node.js 22 and Python 3.12. From the repository root, start the API in one terminal.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r timetrack_backend/requirements.txt
python timetrack_backend/manage.py migrate
python timetrack_backend/manage.py runserver
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` in place of the `source` command.

In a second terminal, start the web app.

```sh
npm ci
npm start -- --port 4200
```

Open [localhost:4200](http://localhost:4200). Select **Erregistratu** to register, then sign in. The clock-in flow uses browser geolocation within 3 km of central Prague. To try it locally, allow location access and use your browser's developer tools to simulate latitude `50.0755` and longitude `14.4378`. Open **Txostenak** to select a date range and export a PDF.

The demo starts with an empty database and generates a temporary Django signing key on startup. Set `DJANGO_SECRET_KEY` locally if you want sessions to survive restarts.
