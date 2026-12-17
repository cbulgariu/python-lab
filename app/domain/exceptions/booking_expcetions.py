class BookingDomainException(Exception):
    pass

class BookingAlreadyCancelled(BookingDomainException):
    pass

class BookingCannotBeCancelled(BookingDomainException):
    pass

class InvalidBookingGuests(BookingDomainException):
    pass

class InvalidCustomerId(BookingDomainException):
    pass

class BookingCannotBeConfirmed(BookingDomainException):
    pass

class BookingNotFound(BookingDomainException):
    pass
