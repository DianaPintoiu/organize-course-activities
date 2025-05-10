from sqlalchemy import create_engine

# Use your actual values or load from .env if needed
DATABASE_URL = "postgresql://postgres:daisy@localhost:5433/postgres"

try:
    engine = create_engine(DATABASE_URL)
    connection = engine.connect()
    print("✅ Connected to the PostgreSQL database successfully.")
    connection.close()
except Exception as e:
    print("❌ Failed to connect to the database.")
    print(f"Error: {e}")
