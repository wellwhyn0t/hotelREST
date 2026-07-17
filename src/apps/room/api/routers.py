
from apps.core.api.routers import AppsRouter
from apps.room.api.views.room import RoomViewSet
from apps.room.api.views.room_type import RoomTypeViewSet

router = AppsRouter()
router.register(r'room', RoomViewSet, basename='room')
router.register(r'room_type', RoomTypeViewSet, basename='room_type')
