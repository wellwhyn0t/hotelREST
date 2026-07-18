from rest_framework_nested.routers import NestedDefaultRouter

from apps.booking.api.views.booking import BookingViewSet
from apps.booking.api.views.booking_guest import BookingGuestViewSet
from apps.booking.api.views.booking_request import BookingRequestViewSet
from apps.core.api.routers import AppsRouter
from apps.room.api.views.room import RoomViewSet

router = AppsRouter()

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
booking_room_router = NestedDefaultRouter(
    router, parent_prefix='booking', lookup='booking'
)
booking_room_router.register(
    r'room',
    RoomViewSet,
    basename=r'booking-room',
)

