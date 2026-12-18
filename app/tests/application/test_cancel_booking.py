import pytest

from app.application.bookings.cancel_booking import CancelBookingService
from app.application.bookings.create_booking import CreateBookingService
from app.infrastructure.unit_of_work.in_memory_unit_of_work import InMemoryUnitOfWork
from app.domain.exceptions.booking_exceptions import BookingAlreadyCancelled

def test_cancel_pending_booking():
    uow = InMemoryUnitOfWork()

    create_booking_service = CreateBookingService(uow)
    cancel_booking_service = CancelBookingService(uow)

    booking = create_booking_service.execute(
        customer_id= 13,
        guests=1
    )
    cancelled_booking = cancel_booking_service.execute(booking.id)
    assert cancelled_booking.status == "cancelled"

def test_cancel_confirmed_booking():
    uow = InMemoryUnitOfWork()

    create_booking_service = CreateBookingService(uow)
    cancel_booking_service = CancelBookingService(uow)

    booking = create_booking_service.execute(
        customer_id= 13,
        guests=1
    )
    booking.status = "confirmed"
    cancelled_booking = cancel_booking_service.execute(booking.id)
    assert cancelled_booking.status == "cancelled"

def test_cancel_cancelled_booking():
    uow = InMemoryUnitOfWork()

    create_booking_service = CreateBookingService(uow)
    cancel_booking_service = CancelBookingService(uow)

    booking = create_booking_service.execute(
        customer_id= 13,
        guests=1
    )
                
    booking.status = "cancelled"
    with pytest.raises(BookingAlreadyCancelled):
        cancel_booking_service.execute(booking.id)  
