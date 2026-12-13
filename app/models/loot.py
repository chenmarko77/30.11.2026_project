from sqlalchemy import DateTime, Enum, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum


from app.database import Base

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
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    quality: Mapped[LootQuality] = mapped_column(Enum(LootQuality), nullable=False)
    category: Mapped[LootCategory] = mapped_column(Enum(LootCategory), nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    borrower_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)

    owner: Mapped["User"] = relationship(back_populates="loot_owned", foreign_keys=[owner_id])
