import matplotlib.pyplot as plt
import pandas as pd
from collections import Counter
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.activity import Activities

# Creează sesiunea DB
db: Session = SessionLocal()

# Interoghează toate preferințele cu join pe activitate pentru a obține numele
results = (
    db.query(Activities.name)
    .join(UserActivityPreferences, Activities.activity_id == UserActivityPreferences.activity_id)
    .all()
)

db.close()

# Numără fiecare activitate selectată
activity_names = [name for (name,) in results]
counts = Counter(activity_names)

# Creează DataFrame sortat descrescător după număr
df = pd.DataFrame(counts.items(), columns=["Activity Name", "Student Count"]).sort_values(by="Student Count", ascending=False)

# Creează figura
plt.figure(figsize=(16, 8))
bars = plt.bar(df["Activity Name"], df["Student Count"], color="#4C72B0")

# Adaugă valori deasupra barelor
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.5, int(yval), ha='center', va='bottom', fontsize=9)

# Setări axă și afișare
plt.title("Number of Students per Preferred Activity", fontsize=14)
plt.xlabel("Activity Name", fontsize=12)
plt.ylabel("Number of Students", fontsize=12)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.7)

# Salvează imaginea
plt.savefig("pictures/student_activity_preferences_barchart1.png")
