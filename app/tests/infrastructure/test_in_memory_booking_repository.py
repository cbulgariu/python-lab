import pytest

from app.infrastructure.repositories.in_memory_booking_repository import InMemoryBookingRepository
from app.domain.entities.booking import Booking
from app.domain.value_objects.guests_count import GuestCount
from uuid import uuid4


def test_save_and_get_booking():
    repository = InMemoryBookingRepository()

    booking = Booking.create(
        customer_id=123,
        guests=GuestCount(4)
    )

    repository.save(booking)

    result = repository.get_by_id(booking.id)

    assert result is not None
    assert result.id == booking.id
    assert result.customer_id == 123

def test_get_non_existing_booking_returns_none():
    repository = InMemoryBookingRepository()

    result = repository.get_by_id(uuid4())

    assert result is None

