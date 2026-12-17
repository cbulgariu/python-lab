from app.domain.repositories.booking_reporitory import BookingRepository
from app.domain.entities.booking import Booking

from uuid import UUID

class CancelBookingService:
    def __init__(self, repository: BookingRepository):
        self.repository = repository

    def execute(self, booking_id: UUID) -> Booking:
        booking = self.repository.get_by_id(booking_id)

        if booking is None:
            raise ValueError("Booking not found")

        booking.cancel()

        return self.repository.save(booking)



