import pandas as pd
from app.database import SessionLocal
from app.models.user_activity_preferences import UserActivityPreferences

df = pd.read_csv("csv/user_activity_preferences.csv")
db = SessionLocal()

db.query(UserActivityPreferences).delete()
db.commit()

for _, row in df.iterrows():
    pref = UserActivityPreferences(
        user_id=int(row["user_id"]),
        activity_id=int(row["activity_id"]),
    )
    db.add(pref)

db.commit()
db.close()

print("✅ UserActivityPreferences inserted successfully.")