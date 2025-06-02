import pandas as pd
from app.database import SessionLocal
from app.models.form_preferences import FormPreference
from sqlalchemy import text

df = pd.read_csv("csv/form_preferences.csv")

db = SessionLocal()

# Optional: clear table before inserting (use with caution!)
db.execute(text("TRUNCATE TABLE form_preferences RESTART IDENTITY CASCADE;"))
db.commit()

for _, row in df.iterrows():
    pref = FormPreference(
        activity_id=int(row["activity_id"]),
        text=row["text"]
    )
    db.add(pref)

db.commit()
db.close()

print("✅ Inserted form preferences.")
