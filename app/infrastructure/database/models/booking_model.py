
from uuid import UUID

from sqlalchemy import Integer, String, Uuid, Index
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base


class BookingModel(Base):

    __tablename__ = "bookings"

    __table_args__ = (
        Index(
            "idx_bookings_customer_status",
            "customer_id",
            "status",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
    )

    customer_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    guests: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
