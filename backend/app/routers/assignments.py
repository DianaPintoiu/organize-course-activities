from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
import os
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.scripts.assign_students import run_ifs_assignment
from fastapi import HTTPException

router = APIRouter(prefix="/algorithm", tags=["Algorithm"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/run")
def run_algorithm(db: Session = Depends(get_db)):
    result = run_ifs_assignment(db)
    return {"success": True, "message": "Algorithm executed successfully", "result": result}

@router.get("/assignments/download", response_class=FileResponse)
def download_excel_file():
    filepath = os.path.abspath("assigned_activities.xlsx")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Assignment file not found")
    return FileResponse(filepath, filename="assigned_activities.xlsx", media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")