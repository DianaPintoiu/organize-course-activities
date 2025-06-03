from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import user, activity, user_activities, user_activities_preferences, form_preferences, user_form_preferences, assignments, auth, admin

# Initialize app
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user.router)
app.include_router(activity.router)
app.include_router(assignments.router)
app.include_router(user_activities.router)
app.include_router(user_activities_preferences.router)
app.include_router(form_preferences.router)
app.include_router(user_form_preferences.router)
app.include_router(auth.router)
app.include_router(admin.router)


# Create tables (runs once at startup)
Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)