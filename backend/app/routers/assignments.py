from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.scripts.assign_students import run_ifs_assignment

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
