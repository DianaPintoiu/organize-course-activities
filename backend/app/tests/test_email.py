from unittest.mock import patch
from datetime import datetime, timedelta
from app.models.user import User
from app.models.activity import Activities
from app.models.user_activities import UserActivities
from app.database import SessionLocal
from app.scripts.send_reminder_scheduler import send_activity_reminders
from app.utils.auth_utils import get_password_hash

def test_email_reminders_mock():
    db = SessionLocal()
    tomorrow = datetime.utcnow() + timedelta(days=1)

    # Create a user
    user = User(
        firstname="Reminder",
        lastname="Student",
        email="reminder@example.com",
        password_hash=get_password_hash("1234"),
        role="student"
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    # Create activity
    activity = Activities(
        name="Reminder Test Activity",
        description="Testing reminder",
        activity_score=1,
        no_of_people_per_activity=1,
        type="lab",
        dates=[tomorrow]
    )
    db.add(activity)
    db.commit()
    db.refresh(activity)

    # Create assignment for tomorrow
    assignment = UserActivities(
        user_id=user.user_id,
        activity_id=activity.activity_id,
        assigned_date=tomorrow
    )
    db.add(assignment)
    db.commit()

    # Patch and test
    with patch("app.scripts.send_reminder_scheduler.send_custom_email") as mock_send:
        send_activity_reminders()
        assert mock_send.called

    db.close()
