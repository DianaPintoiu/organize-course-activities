import pandas as pd
from app.database import SessionLocal
from app.models.user import User

# Load the users CSV
df = pd.read_csv("csv/mock_users_students_15.csv")

db = SessionLocal()

# Optional: clear table before inserting (use with caution!)
# db.query(User).delete()
# db.commit()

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
        preference_person=row["preference_person"]  # 👈 insert as string
    )
    db.add(user)

db.commit()
db.close()

print("✅ Users inserted with full data and preference_person from CSV.")
