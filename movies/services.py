from django.utils import timezone
from .models import Seat


def release_expired_reservations():
    """
    Release seats whose reservation time expired
    """

    expired_seats = Seat.objects.filter(
        status='reserved',
        reserved_until__lt=timezone.now()
    )

    for seat in expired_seats:
        seat.status = 'available'
        seat.reserved_until = None
        seat.save()