from rest_framework import serializers

from apps.booking.models.booking_request import BookingRequest


class BookingRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingRequest
        fields = '__all__'
