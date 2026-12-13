from fastapi import APIRouter

router = APIRouter(prefix="/loot", tags=["loot"])


@router.get("/test")
def test_loot_router():
    return {"message": "Loot router is working"}