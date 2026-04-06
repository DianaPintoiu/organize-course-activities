import pandas as pd
import json
from app.database import SessionLocal
from app.models.user import User
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.user_form_preferences import UserFormPreference
from sqlalchemy import text

# Load the users CSV
df = pd.read_csv("csv/users.csv")

db = SessionLocal()

# Optional: clear table before inserting (use with caution!)
db.execute(text("TRUNCATE TABLE \"user\" RESTART IDENTITY CASCADE;"))
db.commit()

df["teaching_assistant"] = pd.to_numeric(df["teaching_assistant"], errors="coerce").astype("Int64")
df["preference_person"] = df["preference_person"].apply(lambda x: json.loads(x) if pd.notna(x) and isinstance(x, str) else [])

for _, row in df.iterrows():
    # Optional: skip if user already exists
    existing = db.query(User).filter_by(email=row["email"]).first()
    if existing:
        print(f"⚠️ Skipping existing user: {row['email']}")
        continue
    user = User(
        email=row["email"],
        firstname=row["firstname"],
        lastname=row["lastname"],
        role=row["role"],
        password_hash=row["password_hash"],
        preference_person=row["preference_person"],  # 👈 insert as string
        teaching_assistant=int(row["teaching_assistant"]) if pd.notna(row["teaching_assistant"]) else None,  # 👈 insert as integer or None
    )
    db.add(user)

db.commit()
db.close()

print("✅ Users inserted with full data and preference_person from CSV.")
