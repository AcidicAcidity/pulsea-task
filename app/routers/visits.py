from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.client import Client
from app.models.visits import Visit
from app.schemas.visit import VisitResponse
from app.routers.deps import get_client
from app.routers.client import get_active_membership

router = APIRouter(prefix="/clients", tags=["Посещения"])

@router.post("/{client_id}/visits", response_model=VisitResponse, status_code=201)
def mark_visit(
    client: Client = Depends(get_client),
    db: Session = Depends(get_db)
):
    membership = get_active_membership(db, client.id)
    if not membership:
        raise HTTPException(status_code=400, detail="Нет активного абонемента")

    if membership.visits_left is not None:
        membership.visits_left -= 1

    new_visit = Visit(client_id=client.id, membership_id=membership.id)
    db.add(new_visit)
    db.commit()
    db.refresh(new_visit)

    return {
        "id": new_visit.id,
        "client_id": new_visit.client_id,
        "membership_id": new_visit.membership_id,
        "visit_date": new_visit.visit_date,
        "visits_left": membership.visits_left
    }

@router.get("/{client_id}/visits", response_model=List[VisitResponse])
def get_visits(
    client: Client = Depends(get_client),
    db: Session = Depends(get_db)
):
    visits = db.query(Visit).filter(Visit.client_id == client.id).order_by(Visit.visit_date.desc()).all()
    return visits
