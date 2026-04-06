import matplotlib.pyplot as plt
import pandas as pd
from collections import defaultdict
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user_form_preferences import UserFormPreference
from app.models.form_preferences import FormPreference
import textwrap

# DB connection
db: Session = SessionLocal()

# Query full list of (text, user_id)
results = (
    db.query(FormPreference.text, UserFormPreference.user_id)
    .join(UserFormPreference, FormPreference.form_preferences_id == UserFormPreference.form_preferences_id)
    .all()
)

db.close()

# Group by text (regardless of ID)
text_user_map = defaultdict(set)
for text, user_id in results:
    if text:
        text_user_map[text.strip()].add(user_id)

# Convert to sorted dataframe
data = [{"text": k, "count": len(v)} for k, v in text_user_map.items()]
df = pd.DataFrame(data).sort_values("count", ascending=True)

# Wrap long labels for visibility
df["wrapped_text"] = df["text"].apply(lambda t: "\n".join(textwrap.wrap(t, width=40)))

# Plot
plt.figure(figsize=(14, max(6, len(df) * 0.4)))
plt.barh(df["wrapped_text"], df["count"], color="steelblue")
plt.title("Number of Students per Unique Form Preference Text", fontsize=14)
plt.xlabel("Number of Students")
plt.ylabel("Form Preference Text")
plt.grid(axis="x", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("pictures/student_form_preferences_barchart.png")
