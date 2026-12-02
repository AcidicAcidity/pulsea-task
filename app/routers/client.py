from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date

from app.database import get_db
from app.models.client import Client
from app.models.membership import Membership
from app.schemas.client import ClientCreate, ClientResponse
from app.routers.deps import get_client

router = APIRouter(prefix="/clients", tags = ["Клинеты"])

def get_active_membership(db: Session, client_id: int):
    today = date.today()
    return db.query(Membership).filter(
        Membership.client_id == client_id,
        Membership.end_date >= today,
        (Membership.visits_left > 0) | (Membership.visits_left.is_(None))
    ).first()

@router.post("/", response_model=ClientResponse, status_code=201)
def create_client(client_data: ClientCreate, db: Session = Depends(get_db)):
    existing_client = db.query(Client).filter(Client.phone == client_data.phone).first()
    if existing_client:
        raise HTTPException(status_code=409, detail="Клиент с таким номером телефона уже существует.")

    new_client = Client(name=client_data.name, phone=client_data.phone)
    db.add(new_client)
    db.commit()
    db.refresh(new_client)
    return new_client


@router.get("/{client_id}")
def get_client(client: Client = Depends(get_client), db: Session = Depends(get_db)):
    client.active_membership = get_active_membership(db, client.id)
    return client


@router.get("/", response_model=ClientResponse)
def get_client_by_phone(phone: str = Query(...), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.phone == phone).first()
    if not client:
        raise HTTPException(status_code=404, detail="Клиента с таким номером не существует")

    client.active_membership = get_active_membership(db, client.id)
    return client
