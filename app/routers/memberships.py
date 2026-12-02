from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date, timedelta

from app.database import get_db
from app.models.client import Client
from app.models.plan import Plan
from app.models.membership import Membership
from app.schemas.membership import MembershipCreate, MembershipResponse
from app.routers.deps import get_client
from app.routers.client import get_active_membership

router = APIRouter(prefix="/clients", tags=["Абонементы"])

@router.post("/{client_id}/memberships", response_model=MembershipResponse, status_code=201)
def buy_membership(
    data: MembershipCreate,
    client: Client = Depends(get_client),
    db: Session = Depends(get_db)
):
    plan = db.query(Plan).filter(Plan.id == data.plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Тариф не найден")

    if get_active_membership(db, client.id):
        raise HTTPException(status_code=409, detail="У клиента уже есть активный абонемент")

    start = date.today()
    end = start + timedelta(days=plan.days)

    new_membership = Membership(
        client_id=client.id,
        plan_id=plan.id,
        start_date=start,
        end_date=end,
        visits_left=plan.visits
    )
    db.add(new_membership)
    db.commit()
    db.refresh(new_membership)
    return new_membership
