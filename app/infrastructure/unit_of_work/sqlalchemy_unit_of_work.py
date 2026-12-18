from types import TracebackType
from typing import Self

from sqlalchemy.orm import Session, sessionmaker

from app.application.common.unit_of_work import UnitOfWork
from app.infrastructure.repositories.sqlalchemy_booking_repository import (
    SQLAlchemyBookingRepository,
)


class SQLAlchemyUnitOfWork(UnitOfWork):

    def __init__(self, session_factory: sessionmaker):
        self.session_factory = session_factory
        self.session: Session | None = None
        self.bookings: SQLAlchemyBookingRepository | None = None

    def __enter__(self) -> Self:
        self.session = self.session_factory()
        self.bookings = SQLAlchemyBookingRepository(self.session)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        try:
            if exc_type is not None:
                self.rollback()
            else:
                try:
                    self.commit()
                except Exception:
                    self.rollback()
                    raise
        finally:
            if self.session is not None:
                self.session.close()

        return False

    def commit(self) -> None:
        if self.session is None:
            raise RuntimeError("UnitOfWork has not been entered")

        self.session.commit()

    def rollback(self) -> None:
        if self.session is None:
            raise RuntimeError("UnitOfWork has not been entered")

        self.session.rollback()