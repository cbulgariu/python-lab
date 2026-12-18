from app.infrastructure.repositories.in_memory_booking_repository import (
    InMemoryBookingRepository,
)


class InMemoryUnitOfWork:

    def __init__(self):
        self.bookings = InMemoryBookingRepository()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            self.rollback()
        else:
            self.commit()

        return False

    def commit(self):
        pass

    def rollback(self):
        pass