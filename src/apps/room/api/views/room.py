from rest_framework import viewsets

from apps.room.api.serializers.room import RoomSerializer
from apps.room.models.room import Room


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = []
