import pandas as pd
from app.database import SessionLocal
from app.models.user_form_preferences import UserFormPreference

# Încarcă CSV-ul
df = pd.read_csv("csv/user_form_preferences.csv")

# Creează sesiunea DB
db = SessionLocal()

# Șterge preferințele existente (opțional, dacă vrei să le înlocuiești complet)
db.query(UserFormPreference).delete()
db.commit()

# Iterează și adaugă fiecare preferință
for _, row in df.iterrows():
    preference = UserFormPreference(
        user_id=int(row["user_id"]),
        form_preferences_id=int(row["form_preferences_id"])
    )
    db.add(preference)

db.commit()
db.close()

print("✅ UserFormPreferences inserate cu succes în baza de date.")