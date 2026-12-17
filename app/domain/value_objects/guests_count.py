from dataclasses import dataclass
from app.domain.exceptions.booking_expcetions import InvalidBookingGuests

@dataclass(frozen=True)
class GuestCount:
    value: int
    def __post_init__(self):
        if not isinstance(self.value, int) or isinstance(self.value, bool):
            raise InvalidBookingGuests(
                "Guest count must be an integer"
            )
        if not 1<= self.value  <= 10:
            raise InvalidBookingGuests("Guest count must be between 1 and 10")
        