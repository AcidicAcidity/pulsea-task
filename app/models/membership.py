from typing import Optional
from datetime import date
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Membership(Base):
    __tablename__ = "memberships"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    plan_id: Mapped[int] = mapped_column(ForeignKey("plans.id"), nullable=False)

    start_date: Mapped[date] = mapped_column(nullable=False)
    end_date: Mapped[date] = mapped_column(nullable=False)
    visits_left: Mapped[Optional[int]] = mapped_column(nullable=True)

    client: Mapped["Client"] = relationship(back_populates="memberships")
    plan: Mapped["Plan"] = relationship(back_populates="memberships")

    visits: Mapped[list["Visit"]] = relationship(back_populates="membership")
