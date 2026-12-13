from sqlalchemy import DateTime, Enum, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Exchange(Base):
    __tablename__ = "exchanges"
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    borrower_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    loot_id: Mapped[int] = mapped_column(ForeignKey("loot.id"))