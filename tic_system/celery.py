import os
from celery import Celery

# Set Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tic_system.settings')

app = Celery('tic_system')

# Read configuration from settings file with 'CELERY' prefix
app.config_from_object('django.conf:settings', namespace='CELERY')

# Automatically discover tasks.py in all apps
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')

from celery.schedules import crontab

# Celery Beat schedule for periodic tasks
app.conf.beat_schedule = {
    'check-deadlines-every-1-hour': {
        'task': 'tasks.tasks.check_task_deadlines',
        'schedule': crontab(minute=0, hour='*'), # Hourly
    },
    'send-weekly-reports': {
        'task': 'tasks.tasks.generate_weekly_reports',
        'schedule': crontab(minute=0, hour=9, day_of_week='monday'), # Every Monday at 9 AM
    },
}
