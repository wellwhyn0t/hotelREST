from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.booking.api.serializers.booking import (
    BookingSerializer,
    CreateBookingSerializer,
)
from apps.booking.models.booking import Booking


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def get_queryset(self):
        return super().get_queryset()

    def get_serializer(self, *args, **kwargs):
        return super().get_serializer(*args, **kwargs)

    def get_serializer_class(self):
        if self.action == 'create':
            return CreateBookingSerializer
        if self.action == 'update':
            return CreateBookingSerializer
        return self.serializer_class

    def get_serializer_context(self):
        return super().get_serializer_context()

    @action(
        detail=True,
        methods=['post', 'get'],
        url_path='canceled',
    )
    def cancel(self, request, pk):
        booking: Booking = self.get_object()
        booking.cancel()
        return Response(
            {'status': 'canceled'},
            status=status.HTTP_200_OK,
        )
