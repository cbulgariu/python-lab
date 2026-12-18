from fastapi import FastAPI, APIRouter

from app.presentation.routes.bookings import router as bookings_router
from app.presentation.routes.customers import router as customers_router


app = FastAPI(title="Booking Management API")

api_v1 = APIRouter(prefix="/api/v1")

api_v1.include_router(bookings_router)
api_v1.include_router(customers_router)

app.include_router(api_v1)
