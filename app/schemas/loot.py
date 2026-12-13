from typing import Literal

from pydantic import BaseModel, ConfigDict


class LootCreate(BaseModel):
    name: str
    quality: Literal["Common", "Uncommon", "Rare", "Epic", "Legendary"]
    category: Literal["Weapon", "Armor", "Potion", "Misc"]
    owner_id: int
    borrower_id: int | None = None


class LootResponse(LootCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
