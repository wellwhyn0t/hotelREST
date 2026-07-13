from rest_framework import viewsets

from apps.user.api.serializers.guest import GuestSerializer
from apps.user.models.guest import Guest


class GuestViewSet(viewsets.ModelViewSet):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer
    permission_classes = []
