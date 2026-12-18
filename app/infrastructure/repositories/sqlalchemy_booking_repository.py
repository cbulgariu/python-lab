from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.domain.entities.booking import Booking
from app.domain.enums.booking_status import BookingStatus
from app.domain.repositories.booking_repository import BookingRepository
from app.domain.value_objects.guests_count import GuestCount

from app.infrastructure.database.models.booking_model import BookingModel


class SQLAlchemyBookingRepository(BookingRepository):

    def __init__(self, session: Session):
        self.session = session

    def save(self, booking: Booking) -> Booking:
        model = self.session.get(BookingModel, booking.id)

        if model is None:
            model = BookingModel(
                id=booking.id,
                customer_id=booking.customer_id,
                guests=booking.guests.value,
                status=booking.status.value,
            )
            self.session.add(model)

        else:
            model.customer_id = booking.customer_id
            model.guests = booking.guests.value
            model.status = booking.status.value

        self.session.flush()

        return booking

    def get_by_id(self, booking_id: UUID) -> Booking | None:
        model = self.session.get(BookingModel, booking_id)

        if model is None:
            return None

        return self._to_domain(model)

    def delete(self, booking_id: UUID) -> None:
        model = self.session.get(BookingModel, booking_id)

        if model is not None:
            self.session.delete(model)
            self.session.flush()

    def count_active_by_customer(self, customer_id: int) -> int:
        active_statuses = [
            BookingStatus.PENDING.value,
            BookingStatus.CONFIRMED.value,
        ]

        statement = (
            select(func.count())
            .select_from(BookingModel)
            .where(
                BookingModel.customer_id == customer_id,
                BookingModel.status.in_(active_statuses),
            )
        )

        return self.session.scalar(statement) or 0

    @staticmethod
    def _to_domain(model: BookingModel) -> Booking:
        return Booking(
            id=model.id,
            customer_id=model.customer_id,
            guests=GuestCount(model.guests),
            status=BookingStatus(model.status),
        )