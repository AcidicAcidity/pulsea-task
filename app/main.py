from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import engine, Base, SessionLocal
from app.models.plan import Plan
import app.models

from app.routers import plan, client, memberships, visits

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Plan).count() == 0:
            db.add_all([
                Plan(id=1, name="Разовое", visits=1, days=7, price=1000),
                Plan(id=2, name="8 занятий", visits=8, days=30, price=6000),
                Plan(id=3, name="Безлимит", visits=None, days=30, price=9000),
            ])
            db.commit()
    finally:
        db.close()
    yield

app = FastAPI(title="Pulsea API", lifespan=lifespan)

app.include_router(plan.router)
app.include_router(client.router)
app.include_router(memberships.router)
app.include_router(visits.router)

@app.get("/")
def root():
    return {"message": "API работает"}
