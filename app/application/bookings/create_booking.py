from app.application.common.unit_of_work import UnitOfWork
from app.domain.entities.booking import Booking
from app.domain.value_objects.guests_count import GuestCount


class CreateBookingService:

    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def execute(self, customer_id: int, guests: int) -> Booking:
        with self.uow as uow:
            assert uow.bookings is not None

            booking = Booking.create(
                customer_id=customer_id,
                guests=GuestCount(guests),
            )

            return uow.bookings.save(booking)