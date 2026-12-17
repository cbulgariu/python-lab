from app.domain.entities.booking import Booking
from app.domain.repositories.booking_reporitory import BookingRepository
from app.domain.value_objects.guests_count import GuestCount

class CreateBookingService:

    def __init__(self, repository: BookingRepository):
        self.repository = repository

    def execute(self, customer_id: int, guests: int)-> Booking:
        guests_count = GuestCount(guests)

        booking = Booking.create(
            customer_id=customer_id,
            guests=guests_count
        )

        return self.repository.save(booking=booking)