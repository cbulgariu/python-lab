
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.application.bookings.create_booking import CreateBookingService
from app.application.bookings.cancel_booking import CancelBookingService
from app.application.common.unit_of_work import UnitOfWork
from app.presentation.dependencies import get_unit_of_work

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("/")
def create_booking(
    customer_id: int,
    guests: int,
    uow: Annotated[UnitOfWork, Depends(get_unit_of_work)],
):
    service = CreateBookingService(uow)

    booking = service.execute(
        customer_id=customer_id,
        guests=guests,
    )

    return {
        "id": str(booking.id),
        "customer_id": booking.customer_id,
        "guests": booking.guests.value,
        "status": booking.status.value,
    }


@router.post("/{booking_id}/cancel")
def cancel_booking(
    booking_id: UUID,
    uow: Annotated[UnitOfWork, Depends(get_unit_of_work)],
):
    service = CancelBookingService(uow)

    try:
        booking = service.execute(booking_id)
    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc

    return {
        "id": str(booking.id),
        "customer_id": booking.customer_id,
        "guests": booking.guests.value,
        "status": booking.status.value,
    }
