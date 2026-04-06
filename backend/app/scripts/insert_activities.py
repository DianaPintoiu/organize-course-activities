import pandas as pd
from app.database import SessionLocal
from app.models.activity import Activities
from sqlalchemy import text
import json
from datetime import datetime

# Load the CSV
df = pd.read_csv("csv/activities_new_dates.csv")

db = SessionLocal()
# Optional: clear table before inserting (use with caution!)
db.execute(text("TRUNCATE TABLE activities RESTART IDENTITY CASCADE;"))
db.commit()
# ensure proper types for columns
df["teaching_assistant"] = pd.to_numeric(df["teaching_assistant"], errors="coerce").astype("Int64")


for _, row in df.iterrows():
    raw_dates = row.get('dates', '')
    if isinstance(raw_dates, str):
        date_strings = raw_dates.split(',')
    else:
        date_strings = []

    dates = [datetime.fromisoformat(dt.strip()) for dt in date_strings if dt.strip()]

    activity = Activities(
        name=row['name'],
        description=row.get('description', ''),
        no_of_activity=int(row.get('no_of_activity', 1)),
        duration=int(row.get('duration', 0)),
        no_of_people_per_activity=int(row.get('no_of_people_per_activity', 1)),
        dates=dates,
        activity_score=int(row.get('activity_score', 0)),
        min_no_of_activities=int(row.get('min_no_of_activities', 1)),
        max_no_of_activities=int(row.get('max_no_of_activities', 1)),
        type=row.get('type', 'default'),
        teaching_assistant=int(row["teaching_assistant"]) if pd.notna(row["teaching_assistant"]) else None,
    )
    db.add(activity)

db.commit()
db.close()

print("✅ Activities inserted successfully.")
