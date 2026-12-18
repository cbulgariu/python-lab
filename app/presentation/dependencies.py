from collections.abc import Generator

from app.infrastructure.database.session import SessionFactory
from app.infrastructure.unit_of_work.sqlalchemy_unit_of_work import (
    SQLAlchemyUnitOfWork,
)


def get_unit_of_work() -> Generator[SQLAlchemyUnitOfWork, None, None]:
    yield SQLAlchemyUnitOfWork(SessionFactory)

def verify_token():
    print("Token verification executed")    