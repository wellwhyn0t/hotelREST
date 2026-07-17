from rest_framework import viewsets

from apps.room.api.serializers.room_type import RoomTypeSerializer
from apps.room.models.room_type import RoomType


class RoomTypeViewSet(viewsets.ModelViewSet):
    queryset = RoomType.objects.all()
    serializer_class = RoomTypeSerializer
    permission_classes = []
    ordering_fields = ['cost', 'capacity', 'name', 'created_at']

    filterset_fields = ['cost', 'capacity']
    search_fields = ['name', 'description']
