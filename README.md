# TIC - Automated Task Dashboard

An interactive, automated task management system designed for Admins and Coordinators.

## 🚀 Features
- **Interactive Dashboard:** Premium UI with real-time stats and progress charts.
- **Live Monitoring:** Auto-updating screen (every 30s) using Fetch API.
- **Automated Workflows:** Django Signals for auto-status updates (Progress -> Status).
- **Overdue Detection:** Celery background tasks to notify users of missed deadlines.
- **Weekly PDF Reports:** Professional automated reporting using ReportLab.
- **Support Bot:** Floating help assistant for technical support.

## 📂 Project Structure
```text
TIC project/
├── tic_system/          # Main Django project settings & Celery config
├── tasks/               # Core application logic (Models, Views, Signals, Tasks)
├── templates/           # HTML templates (Dashboard, Live, Login)
├── static/              # Assets
│   ├── css/             # Stylesheets (Vanilla CSS + Tailwind)
│   └── js/              # Frontend logic (Chart.js, Fetch API)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (Database, Email)
└── manage.py            # Django command-line utility
```

## 🛠️ Tech Stack
- **Backend:** Django, Celery, PostgreSQL
- **Frontend:** Vanilla JS, Tailwind CSS, Chart.js
- **Broker:** Redis
- **Tooling:** ReportLab (PDF), Dotenv

## ⚙️ Setup
1. Clone the repository.
2. Create and activate a virtual environment: `python -m venv venv`.
3. Install dependencies: `pip install -r requirements.txt`.
4. Configure `.env` with your database and email credentials.
5. Apply migrations: `python manage.py migrate`.
6. Run the server: `python manage.py runserver`.
7. Start Celery worker: `celery -A tic_system worker -l info`.
8. Start Celery beat: `celery -A tic_system beat -l info`.
