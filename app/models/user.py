from sqlalchemy import DateTime, Enum, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    age: Mapped[int] = mapped_column()
    loot_owned: Mapped[list["Loot"]] = relationship(back_populates="owner", foreign_keys="[Loot.owner_id]")
    loot_borrowed: Mapped[list["Loot"]] = relationship(back_populates="borrower", foreign_keys="[Loot.borrower_id]")
    exchanges_get: Mapped[list["Exchange"]] = relationship(back_populates="borrower", foreign_keys="[Exchange.borrower_id]")
    exchanges_give: Mapped[list["Exchange"]] = relationship(back_populates="owner", foreign_keys="[Exchange.owner_id]")

class Loot(Base):
    __tablename__ = "loot"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    quality: Mapped[str] = mapped_column(Enum("Common", "Uncommon", "Rare", "Epic", "Legendary"))
    category: Mapped[str] = mapped_column(Enum("Weapon", "Armor", "Potion", "Misc"))
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    borrower_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=True)

    owner: Mapped["User"] = relationship(back_populates="loot_owned", foreign_keys=[owner_id])
    borrower: Mapped["User"] = relationship(back_populates="loot_borrowed", foreign_keys=[borrower_id])
    exchanges: Mapped[list["Exchange"]] = relationship(back_populates="loot", foreign_keys="[Exchange.loot_id]")


class Exchange(Base):
    __tablename__ = "exchanges"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    borrower_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    loot_id: Mapped[int] = mapped_column(ForeignKey("loot.id"))

    