from rest_framework import serializers

from apps.booking.models.booking_guest import BookingGuest


class BookingGuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingGuest
        fields = '__all__'
