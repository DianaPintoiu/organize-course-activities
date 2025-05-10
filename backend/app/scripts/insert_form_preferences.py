import pandas as pd
from app.database import SessionLocal
from app.models.form_preferences import FormPreference

df = pd.read_csv("csv/form_preferences_with_ids.csv")

db = SessionLocal()

for _, row in df.iterrows():
    pref = FormPreference(
        activity_id=int(row["activity_id"]),
        text=row["preference_text"]
    )
    db.add(pref)

db.commit()
db.close()

print("✅ Inserted form preferences.")
