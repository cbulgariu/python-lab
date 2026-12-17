import pytest

from app.application.bookings.cancel_booking import CancelBookingService
from app.application.bookings.create_booking import CreateBookingService
from app.infrastructure.repositories.in_memory_booking_repository import InMemoryBookingRepository
from app.domain.exceptions.booking_expcetions import BookingAlreadyCancelled

def test_cancel_pending_booking():
        repository = InMemoryBookingRepository()
        create_booking_service = CreateBookingService(repository)
        cancel_booking_service = CancelBookingService(repository)

        booking = create_booking_service.execute(
            customer_id= 13,
            guests=1
        )
        cancelled_booking = cancel_booking_service.execute(booking.id)
        assert cancelled_booking.status == "cancelled"

def test_cancel_confirmed_booking():
    repository = InMemoryBookingRepository()
    create_booking_service = CreateBookingService(repository)
    cancel_booking_service = CancelBookingService(repository)

    booking = create_booking_service.execute(
        customer_id= 13,
        guests=1
    )
    booking.status = "confirmed"
    cancelled_booking = cancel_booking_service.execute(booking.id)
    assert cancelled_booking.status == "cancelled"

def test_cancel_cancelled_booking():
    repository = InMemoryBookingRepository()
    create_booking_service = CreateBookingService(repository)
    cancel_booking_service = CancelBookingService(repository)

    booking = create_booking_service.execute(
        customer_id= 13,
        guests=1
    )
                
    booking.status = "cancelled"
    with pytest.raises(BookingAlreadyCancelled):
        cancel_booking_service.execute(booking.id)  
