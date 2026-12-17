from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_create_boooking_service
from app.application.bookings.create_booking import CreateBookingService
from app.schemas.booking import BookingCreateRequest, BookingResponse

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

@router.post(
    "",
    response_model = BookingResponse,
    status_code = status.HTTP_201_CREATED,
)
def create_booking(
    request: BookingCreateRequest,
    service: CreateBookingService = Depends(
        get_create_boooking_service
    )
):
    try:
        booking = service.execute(
            customer_id= request.customer_id,
            guests= request.guests
        )

        return BookingResponse(
            id=booking.id,
            customer_id=booking.customer_id,
            guests=booking.guests.value,
            status=booking.status.value,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code= status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail = str(exec)
        ) from exec

    