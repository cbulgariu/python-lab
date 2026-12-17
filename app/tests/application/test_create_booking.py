import pytest

from app.application.bookings.create_booking import CreateBookingService
from app.infrastructure.repositories.in_memory_booking_repository import InMemoryBookingRepository
from app.domain.exceptions.booking_expcetions import InvalidBookingGuests
from app.domain.enums.booking_status import BookingStatus
from uuid import UUID

def test_create_booking_succesfully():
    repository = InMemoryBookingRepository()
    service = CreateBookingService(repository)

    booking = service.execute(
        customer_id=15,
        guests=4
    )

    assert booking.customer_id == 15
    assert booking.guests.value == 4
    assert booking.status == BookingStatus.PENDING
    assert isinstance(booking.id, UUID)

    saved_booking = repository.get_by_id(booking.id)

    assert saved_booking is not None
    assert booking.id == saved_booking.id

def test_create_booking_with_invalid_guests():
    repository = InMemoryBookingRepository()
    service = CreateBookingService(repository)

    with pytest.raises(InvalidBookingGuests):
        service.execute(
            customer_id=15,
            guests=11
        )
    assert len(repository.bookings) == 0    
        


