from rest_framework import viewsets

from apps.room.api.serializers.room import RoomSerializer
from apps.room.models.room import Room


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.select_related('room_type').all()
    serializer_class = RoomSerializer
    permission_classes = []
    ordering_fields = ['room_type', 'number']
    filterset_fields = ['room_type']
    search_fields = []

    def get_queryset(self):
        pass

    def get_serializer(self, *args, **kwargs):
        pass

    def get_serializer_class(self):
        pass
    
