from rest_framework import routers

from apps.room.api.views.room import RoomViewSet
from apps.room.api.views.room_type import RoomTypeViewSet

router = routers.SimpleRouter()
router.register(r'room', RoomViewSet, basename='room')
router.register(r'room_type', RoomTypeViewSet, basename='room_type')
