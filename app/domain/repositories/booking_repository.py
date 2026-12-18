from abc import ABC, abstractmethod
from uuid import UUID

from app.domain.entities.booking import Booking

class BookingRepository(ABC):

    @abstractmethod
    def save(self, booking: Booking) -> Booking:
        pass

    @abstractmethod
    def get_by_id(self, booking_id: UUID) -> Booking | None: 
        pass

    @abstractmethod
    def delete(self, booking_id: UUID) -> bool:
        pass

    @abstractmethod
    def count_active_by_customer(self, customer_id:int) -> int:
        pass
