from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models import LostFoundItem, User
from app.schema import LostFoundCreate, LostFoundOut
from app.core.db import get_db
from app.core.security import require_admin
from typing import List

router = APIRouter()

# ----------------------
# GET /lost-found
# ----------------------
@router.get("/lost-found", response_model=List[LostFoundOut])
def get_all_lost_found(db: Session = Depends(get_db)):
    lost_founds = db.query(LostFoundItem).order_by(LostFoundItem.created_at.desc()).all()

    print(lost_founds)
    return lost_founds
