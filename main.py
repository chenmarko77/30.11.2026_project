import sys
from pathlib import Path

sys.pycache_prefix = str(Path(__file__).resolve().parent / "__pycache__")

from fastapi import FastAPI
from app.routers import user, loot, exchange
from fastapi.responses import HTMLResponse
from app.database import init_db

init_db()

app = FastAPI()

app.include_router(user.router)
app.include_router(loot.router)
app.include_router(exchange.router)

@app.get("/")
def main_page():
    index_path = Path(__file__).resolve().parent / "index.html"
    return HTMLResponse(index_path.read_text(encoding="utf-8"))

"""
user:
id:  
name: str
age: int


loot_owned: list[loot]
loot_borrowed: list[loot]
exchanges_get: list[Exchange]

loot
id: int
name: str
owner_id: int
qality: Enum(LootQuality)
quantity: int

owner: User
borrower: User


Exchange
id
owner_id
borrower_id
 loot_id

 
 owner: User
 borrower: User
 loot: Loot
"""