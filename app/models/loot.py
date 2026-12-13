from sqlalchemy import DateTime, Enum, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum


from app.database import Base
from app.models.user import User

class LootQuality(str, enum.Enum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"



class LootCategory(str, enum.Enum):
    VIDEO_GAME = "video_game"
    BOOK = "book"
    COMICS = "comics"
    BOARD_GAME = "board_game"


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

