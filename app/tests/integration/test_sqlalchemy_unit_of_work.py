import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.infrastructure.database.base import Base
from app.infrastructure.unit_of_work.sqlalchemy_unit_of_work import (
    SQLAlchemyUnitOfWork,
)
from app.domain.entities.booking import Booking
from app.domain.value_objects.guests_count import GuestCount


@pytest.fixture
def session_factory(tmp_path):
    database_file = tmp_path / "test.db"

    engine = create_engine(
        f"sqlite:///{database_file}",
    )

    Base.metadata.create_all(engine)

    factory = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

    yield factory

    engine.dispose()

def test_unit_of_work_commits_changes(session_factory):
    uow = SQLAlchemyUnitOfWork(session_factory)

    with uow:
        assert uow.bookings is not None

        booking = Booking.create(
            customer_id=123,
            guests=GuestCount(4),
        )

        uow.bookings.save(booking)

    # Tranzacția s-a încheiat.
    # Verificăm datele folosind o sesiune nouă.
    with session_factory() as session:
        from app.infrastructure.database.models.booking_model import (
            BookingModel,
        )

        saved = session.get(BookingModel, booking.id)

        assert saved is not None
        assert saved.customer_id == 123
        assert saved.guests == 4    

def test_unit_of_work_rolls_back_changes(session_factory):
    uow = SQLAlchemyUnitOfWork(session_factory)

    with pytest.raises(RuntimeError):
        with uow:
            assert uow.bookings is not None

            booking = Booking.create(
                customer_id=123,
                guests=GuestCount(4),
            )

            uow.bookings.save(booking)

            raise RuntimeError("Simulated failure")

    with session_factory() as session:
        from app.infrastructure.database.models.booking_model import (
            BookingModel,
        )

        saved = session.get(BookingModel, booking.id)

        assert saved is None