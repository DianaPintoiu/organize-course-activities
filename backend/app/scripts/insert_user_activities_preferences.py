from app.database import SessionLocal
from app.models.user import User
from app.models.activity import Activities
from app.models.user_activity_preferences import UserActivityPreferences
import random

db = SessionLocal()

users = db.query(User).all()
activities = db.query(Activities).all()

# For each user, randomly select 4 activities they prefer
for user in users:
    selected = random.sample(activities, k=min(4, len(activities)))
    for activity in selected:
        entry = UserActivityPreferences(
            user_id=user.user_id,
            activity_id=activity.activity_id
        )
        db.add(entry)

db.commit()
db.close()

print("✅ User activity preferences inserted.")