from dataclasses import dataclass
from uuid import UUID, uuid4
from app.domain.enums.booking_status import BookingStatus
from app.domain.exceptions.booking_exceptions import (
    BookingCannotBeCancelled, 
    BookingAlreadyCancelled,
    InvalidBookingGuests,
    InvalidCustomerId,
    BookingCannotBeConfirmed
)
from app.domain.value_objects.guests_count import GuestCount

@dataclass
class Booking:
    customer_id: int
    guests: GuestCount
    id: UUID
    status: str

    MAX_GUESTS = 10

    @classmethod
    def create(cls, customer_id: int, guests: GuestCount)-> "Booking":
        if customer_id <= 0:
            raise InvalidCustomerId("Invalid customer ID")

        if not isinstance(guests, GuestCount):
            raise TypeError("Guests must be a GuestCount")

        return cls(
            id=uuid4(),
            customer_id = customer_id,
            guests = guests,
            status = BookingStatus.PENDING
        )

    def confirm(self) -> None:
        if self.status != BookingStatus.PENDING:
            raise BookingCannotBeConfirmed(
                "Only pending bookings can be confirmed"
            )

        self.status = BookingStatus.CONFIRMED

    def cancel(self)-> None:
        if self.status == BookingStatus.CANCELLED:
            raise BookingAlreadyCancelled("Reservation already cancelled")

        if self.status not in (BookingStatus.PENDING, BookingStatus.CONFIRMED):
            raise BookingCannotBeCancelled(
                f"Booking with status {self.status.value} cannot be cancelled"
            )

        self.status = BookingStatus.CANCELLED
