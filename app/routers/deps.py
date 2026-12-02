from fastapi import Depends, HTTPException, Path
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.client import Client

def get_client(
        client_id: int = Path(..., description="ID клиента"),
        db: Session = Depends(get_db)
    ) -> Client :
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Клиент не найден.")
    return client
