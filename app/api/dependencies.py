from app.application.bookings.create_booking import CreateBookingService
from app.infrastructure.repositories.in_memory_booking_repository import InMemoryBookingRepository

booking_repository = InMemoryBookingRepository()

def get_create_boooking_service() -> CreateBookingService:
    return CreateBookingService(
        repository = booking_repository
        )

