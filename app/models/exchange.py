from sqlalchemy import DateTime, Enum, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.loot import Loot
from app.models.user import User

class Exchange(Base):
    __tablename__ = "exchanges"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    borrower_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    loot_id: Mapped[int] = mapped_column(ForeignKey("loot.id"))
    
    loot: Mapped["Loot"] = relationship("Loot", foreign_keys=[loot_id], 
                                        back_populates="exchanges")
    borrower: Mapped["User"] = relationship("User", foreign_keys=[borrower_id], 
                                            back_populates="exchanges_get")
    owner: Mapped["User"] = relationship("User", foreign_keys=[owner_id], 
                                                back_populates="exchanges_give")