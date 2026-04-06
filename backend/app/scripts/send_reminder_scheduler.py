from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from sqlalchemy import Date
from app.database import SessionLocal
from app.models.user import User
from app.models.user_activities import UserActivities
from app.models.activity import Activities
from datetime import datetime, timedelta
from app.utils.email import send_custom_email

app = FastAPI()
scheduler = BackgroundScheduler()

def send_activity_reminders():
    db = SessionLocal()
    now = datetime.utcnow()
    tomorrow = now + timedelta(days=1)
    tomorrow_date = tomorrow.date()
    # Find all activities scheduled for tomorrow
    activities_tomorrow = (
        db.query(UserActivities)
        .join(Activities, UserActivities.activity_id == Activities.activity_id)
        .filter(UserActivities.assigned_date != None)
        .filter(UserActivities.assigned_date.cast(Date) == tomorrow_date)
        .all()
    )
    for assignment in activities_tomorrow:
        user = db.query(User).filter_by(user_id=assignment.user_id).first()
        activity = db.query(Activities).filter_by(activity_id=assignment.activity_id).first()

        if user and activity:
            subject = "Reminder: Upcoming Activity Tomorrow"
            body = (
                f"Hello {user.firstname},\n\n"
                f"You have an assigned activity scheduled for tomorrow: {activity.name}.\n"
                f"Scheduled Date & Time: {assignment.assigned_date.strftime('%Y-%m-%d %H:%M')}\n"
                f"\nPlease make sure to attend.\n\n"
                f"Best regards,\nActivity Coordination Team"
            )
            # print(f"Sending reminder email to {user.email} for activity {activity.name}")
            send_custom_email(to=user.email, subject=subject, body=body)

    db.close()

def start_reminder_scheduler():
    """Start the reminder scheduler."""

    # Run the job every day at 8 AM UTC
    scheduler.add_job(send_activity_reminders, CronTrigger(hour=8, minute=0))
    scheduler.start()


    @app.on_event("shutdown")
    def shutdown_event():
        scheduler.shutdown()