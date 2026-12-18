from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.domain.entities.booking import Booking
from app.domain.value_objects.guests_count import GuestCount
from app.domain.enums.booking_status import BookingStatus

from app.infrastructure.database.base import Base
from app.infrastructure.repositories.sqlalchemy_booking_repository import (
    SQLAlchemyBookingRepository,
)


def test_save_and_get_booking():

    engine = create_engine("sqlite+pysqlite:///:memory:")

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        repository = SQLAlchemyBookingRepository(session)

        booking = Booking.create(
            customer_id=123,
            guests=GuestCount(4),
        )

        repository.save(booking)
        session.commit()

        result = repository.get_by_id(booking.id)

        assert result is not None
        assert result.id == booking.id
        assert result.customer_id == 123
        assert result.guests.value == 4
        assert result.status == BookingStatus.PENDING

    engine.dispose()