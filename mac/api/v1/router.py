from fastapi import APIRouter
from mac.api.v1.endpoints import cars

router = APIRouter()
router.include_router(cars.router, prefix="/cars", tags=["Cars"])
