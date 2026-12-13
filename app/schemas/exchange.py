from pydantic import BaseModel, ConfigDict


class ExchangeCreate(BaseModel):
    owner_id: int
    borrower_id: int
    loot_id: int


class ExchangeResponse(ExchangeCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
