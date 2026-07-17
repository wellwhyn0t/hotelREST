from rest_framework import serializers

from apps.room.models.room import Room
from apps.room.models.room_type import RoomType


class RoomTypeBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomType
        fields = [
            'pk',
            'name',
            'cost',
            'capacity',
        ]


class CreateRoomSerializer(serializers.ModelSerializer):
    room_type = RoomTypeBriefSerializer(read_only=True)

    class Meta:
        model = Room
        # fields = '__all__'
        fields = [
            'pk',
            'number',
            'floor',
            'room_type',
        ]


class RoomSerializer(serializers.ModelSerializer):
    room_type = RoomTypeBriefSerializer(read_only=True)

    class Meta:
        model = Room
        # fields = '__all__'
        fields = [
            'pk',
            'number',
            'floor',
            'room_type',
        ]
