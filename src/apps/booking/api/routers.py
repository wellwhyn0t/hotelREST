from rest_framework import routers

from apps.booking.api.views.booking import BookingViewSet
from apps.booking.api.views.booking_guest import BookingGuestViewSet
from apps.booking.api.views.booking_request import BookingRequestViewSet

router = routers.SimpleRouter()
router.register(
    r'booking_request',
    BookingRequestViewSet,
    basename='booking_request',
)
router.register(
    r'booking_guest',
    BookingGuestViewSet,
    basename='booking_guest',
)
router.register(
    r'booking',
    BookingViewSet,
    basename='booking',
)
