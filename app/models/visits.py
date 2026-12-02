from datetime import datetime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Visit(Base):
    __tablename__ = "visits"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    membership_id: Mapped[int] = mapped_column(ForeignKey("memberships.id"), nullable=False)

    visit_date: Mapped[datetime] = mapped_column(default=datetime.now, nullable=False)

    client: Mapped["Client"] = relationship(back_populates="visits")
    membership: Mapped["Membership"] = relationship(back_populates="visits")
