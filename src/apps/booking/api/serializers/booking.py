from rest_framework import serializers

from apps.booking.models.booking import Booking
from apps.room.models.room import Room
from apps.room.models.room_type import RoomType


class RoomTypeBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomType
        fields = [
            'name',
            'cost',
        ]


class RoomBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = [
            'number',
            'floor',
        ]


class BookingSerializer(serializers.ModelSerializer):
    room = RoomBriefSerializer()

    # room_type = RoomTypeBriefSerializer(read_only=True)
    class Meta:
        model = Booking
        fields = [
            'pk',
            'check_in',
            'check_out',
            'status',
            'room',
            'guest',
            'created_at',
            # 'room_type',
        ]


class CreateBookingSerializer(serializers.ModelSerializer):
    # room_type = RoomTypeBriefSerializer(read_only=True)
    class Meta:
        model = Booking
        fields = [
            'check_in',
            'check_out',
            'status',
            'room',
            'guest',
            'created_at',
            # 'room_type',
        ]
