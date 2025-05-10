import pandas as pd
from app.database import SessionLocal
from app.models.activity import Activities

# Load the CSV
df = pd.read_csv("csv/Cleaned_Activities.csv")

db = SessionLocal()

for _, row in df.iterrows():
    activity = Activities(
        name=row['name'],
        description=row.get('description', ''),
        no_of_activity=int(row.get('no_of_activity', 1)),
        duration=int(row.get('duration', 0)),
        no_of_people_per_activity=int(row.get('no_of_people_per_activity', 1)),
        dates=row.get('dates', ''),
        activity_score=int(row.get('activity_score', 0)),
        min_no_of_activities=int(row.get('min_no_of_activities', 1)),
        max_no_of_activities=int(row.get('max_no_of_activities', 1))
    )
    db.add(activity)

db.commit()
db.close()

print("✅ Activities inserted successfully.")
