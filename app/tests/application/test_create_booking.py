import pytest
from app.infrastructure.unit_of_work.in_memory_unit_of_work import (
    InMemoryUnitOfWork,
)

from app.application.bookings.create_booking import CreateBookingService
from app.domain.exceptions.booking_exceptions import InvalidBookingGuests


def test_create_booking_succesfully():
    uow = InMemoryUnitOfWork()
    service = CreateBookingService(uow)

    booking = service.execute(
        customer_id=15,
        guests=4,
    )

    assert booking.customer_id == 15
    assert booking.guests.value == 4


def test_create_booking_with_invalid_guests():
    uow = InMemoryUnitOfWork()
    service = CreateBookingService(uow)

    with pytest.raises(InvalidBookingGuests):
        service.execute(
            customer_id=15,
            guests=11,
        )