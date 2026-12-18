from fastapi import APIRouter

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"],
)


@router.get("/")
def list_bookings():
    return {"message": "List bookings"}


@router.post("/")
def create_booking():
    return {"message": "Create booking"}


@router.get("/{booking_id}")
def get_booking(booking_id: str):
    return {"booking_id": booking_id}