from uuid import UUID

from app.application.common.unit_of_work import UnitOfWork
from app.domain.entities.booking import Booking


class CancelBookingService:

    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def execute(self, booking_id: UUID) -> Booking:

        with self.uow as uow:
            booking = uow.bookings.get_by_id(booking_id)

            if booking is None:
                raise ValueError("Booking not found")

            booking.cancel()

            return uow.bookings.save(booking)