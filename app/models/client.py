from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Client(Base):
    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(nullable=False)
    phone: Mapped[str] = mapped_column(unique=True, index=True ,nullable=False)

    memberships: Mapped[list["Membership"]] = relationship(back_populates="client")
    visits: Mapped[list["Visit"]] = relationship(back_populates="client")
