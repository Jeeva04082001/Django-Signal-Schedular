from apscheduler.schedulers.background import BackgroundScheduler
from django_apscheduler.jobstores import DjangoJobStore, register_events
from datetime import datetime, timedelta, time
from django.utils import timezone
from .models import ReportLog

def insert_daily_log():
    """Insert a record into report_log table once daily."""
    now = timezone.now()
    ReportLog.objects.create(
        title=f"Daily Report - {now.strftime('%Y-%m-%d')}",
        message=f"This log was created automatically at {now.strftime('%H:%M:%S')} by the daily scheduler."
    )
    print(f"✅ Daily log inserted at {now}")

def start_scheduler():
    scheduler = BackgroundScheduler()
    # scheduler.add_job(DjangoJobStore(), "default")

    # Define the daily trigger time (00:00 midnight)
    run_time = time(13, 18)  # 00:00 midnight
    now = datetime.now()
    next_run = datetime.combine(now, run_time)

    # If it's already past today's run time, schedule for tomorrow
    if next_run < now:
        next_run += timedelta(days=1)

    scheduler.add_job(
        insert_daily_log,
        trigger='interval',
        days=1,
        next_run_time=next_run,  # start from midnight
        id='daily_log_job',
        replace_existing=True
    )

    # register_events(scheduler)
    scheduler.start()
    print('Scheduler started successfully')
    print(f"🕛 Scheduler started — next daily log will run at {next_run}")
