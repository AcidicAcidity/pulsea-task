from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Plan(Base):
    __tablename__ = "plans"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(nullable=False)

    visits: Mapped[Optional[int]] = mapped_column(nullable=True)
    days: Mapped[int] = mapped_column(nullable=False)
    price: Mapped[int] = mapped_column(nullable=False)

    memberships: Mapped[list["Membership"]] = relationship(back_populates="plan")
