from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models import LostFoundItem, User
from app.schema import LostFoundCreate, LostFoundOut
from app.core.db import get_db
from app.core.security import require_admin, get_current_user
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

# ---------------------------
# GET /lost-found/{id}
# ---------------------------
@router.get("/lost-found/{id}", response_model=LostFoundOut)
def get_lost_found_by_id(
    id: int,
    db: Session = Depends(get_db)
):
    lost_found = db.query(LostFoundItem).filter(LostFoundItem.id == id).first()
    if not lost_found:
        raise HTTPException(status_code=404, detail="Lost and found entry not found")
    
    print(lost_found)
    return lost_found

# ------------------------
# POST /lost-found
# ------------------------
@router.post("/lost-found", status_code=201)
def create_lost_found(
    payload: LostFoundCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    lost_found = LostFoundItem(
        title = payload.title,
        image_url = payload.image_url,
        description = payload.description,
        is_found = payload.is_found,
        created_by = current_user.username
    )
    db.add(lost_found)
    db.commit()
    db.refresh(lost_found)
    return {"message": "Lost and found entry created", "id": lost_found.id}

# ----------------------------------------
# DELETE /admin/lost-found/{id}/delete
# ----------------------------------------
@router.delete("/admin/lost-found/{id}/delete")
def delete_lost_found(
    id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    lost_found = db.query(LostFoundItem).filter(LostFoundItem.id == id).first()
    if not lost_found:
        raise HTTPException(status_code=404, detail="Lost and found entry not found")
    
    db.delete(lost_found)
    db.commit()
    return {"message": "Lost and found entry deleted"}
