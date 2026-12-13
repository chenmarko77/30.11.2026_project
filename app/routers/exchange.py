from fastapi import APIRouter

router = APIRouter(prefix="/exchanges", tags=["exchanges"])


@router.get("/test")
def test_exchange_router():
    return {"message": "Exchange router is working"}
