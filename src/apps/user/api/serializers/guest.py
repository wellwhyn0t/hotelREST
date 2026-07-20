from phonenumber_field.serializerfields import PhoneNumberField
from rest_framework import serializers

from apps.user.models.guest import Guest


class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guest
        fields = '__all__'


class GuestProfileSerializer(serializers.ModelSerializer):
    """
    Сериализатор для профиля информации гостя
    """

    phone = PhoneNumberField(region='RU')

    class Meta:
        model = Guest
        fields = [
            'first_name',
            'last_name',
            'middle_name',
            'passport_info',
            'phone',
        ]
        extra_kwargs = {
            'first_name': {'required': False, 'allow_blank': True},
            'last_name': {'required': False, 'allow_blank': True},
            'middle_name': {'required': False, 'allow_blank': True},
            'phone': {'required': False, 'allow_blank': True},
            'passport_info': {'required': False, 'allow_blank': True},
        }
