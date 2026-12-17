import pytest

from app.domain.value_objects.guests_count import GuestCount
from app.domain.exceptions.booking_expcetions import InvalidBookingGuests

def test_guest_count_valid():
    guests = GuestCount(4)

    assert guests.value == 4

@pytest.mark.parametrize("value", [0, 11, -1, True, "4"])
def test_guests_count_invalid(value):
    with pytest.raises(InvalidBookingGuests):
        GuestCount(value)

def test_guest_count_is_immutable():
    guests = GuestCount(4)        

    with pytest.raises(AttributeError):
        guests.value = 5