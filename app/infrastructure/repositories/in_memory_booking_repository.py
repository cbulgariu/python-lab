from uuid import UUID

from app.domain.entities.booking import Booking
from app.domain.repositories.booking_reporitory import BookingRepository
from app.domain.enums.booking_status import BookingStatus

class InMemoryBookingRepository(BookingRepository):
    def __init__(self):
        self.bookings: dict[UUID, Booking] = {}

    def save(self, booking: Booking)-> Booking:
        self.bookings[booking.id] = booking
        return booking

    def get_by_id(self, booking_id: UUID)-> Booking | None:
        return self.bookings.get(booking_id)

    def delete(self, booking_id: UUID) -> None:
        self.bookings.pop(booking_id, None)

    def count_active_by_customer(self, customer_id) -> int:
        active_statuses = {
            BookingStatus.PENDING,
            BookingStatus.CONFIRMED
        }

        return sum(
            1
            for booking in self.bookings.values()
            if booking.customer_id == customer_id
            and booking.status in active_statuses
        )
            
    