import pytest
import os
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app
from app.models.user import User
from app.models.form_preferences import FormPreference
from app.models.user_form_preferences import UserFormPreference
from app.models.activity import Activities
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.user_activities import UserActivities
from app.utils.auth_utils import get_password_hash
from datetime import datetime, timedelta

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override FastAPI's DB dependency
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = TestingSessionLocal()
    # create test student, id = 1
    student = User(
        firstname="Test",
        lastname="Student",
        email="student1@example.com",
        password_hash=get_password_hash("1234"),  # adjust hash function
        role="student",
        preference_person=[2,3],
    )
    # create test TA, id = 2
    ta = User(
        firstname="Test",
        lastname="TA",
        email="ta1@example.com",
        password_hash=get_password_hash("1234"),
        role="ta"
    )
    # create test student, id = 3
    student2 = User(
        firstname="Test2",
        lastname="Student2",
        email="student2@example.com",
        password_hash=get_password_hash("1234"),  # adjust hash function
        role="student",
        preference_person=[2,3],
    )
    # create activity id=1
    activity = Activities(
        name="Test Activity",
        description="This is a test activity.",
        activity_score=1,
        no_of_people_per_activity=2,
        dates=[datetime.utcnow() + timedelta(days=1)],
        type="test_type",
    )
    # create form preferences id=1
    form_preference = FormPreference(
        activity_id=1,
        text="Test Form Preference",
    )
    # create form preferences for student id=1
    user_form_preference = UserFormPreference(
        user_id=1,
        form_preferences_id=1, 
    )
    # create user activity preferences for student id=1
    user_activity_preferences = UserActivityPreferences(
        user_id=1,
        activity_id=1,
    )
    # created user activities for student id=1
    user_activities = UserActivities(
        user_id=1,
        activity_id=1,
        assigned_date=datetime.utcnow() + timedelta(days=1),  # Assigning for tomorrow
    )

    db.add_all([student, ta, student2, form_preference, user_form_preference, activity, user_activities, user_activity_preferences])
    db.commit()
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)
