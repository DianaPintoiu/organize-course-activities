from app.database import SessionLocal
from app.models.user import User
from app.models.form_preferences import FormPreference
from app.models.user_form_preferences import UserFormPreference
import random

db = SessionLocal()

# Load all users and all form preferences
users = db.query(User).all()
form_prefs = db.query(FormPreference).all()

# For each user, randomly assign 3 form preferences
for user in users:
    selected = random.sample(form_prefs, k=min(3, len(form_prefs)))
    for pref in selected:
        entry = UserFormPreference(
            user_id=user.user_id,
            form_preferences_id=pref.form_preferences_id
        )
        db.add(entry)

db.commit()
db.close()

print("✅ User form preferences inserted.")