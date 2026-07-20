from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.user.api.serializers.guest import GuestProfileSerializer, GuestSerializer
from apps.user.services import GuestService, UserService
from apps.user.validators import validate_email_true

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    guest = GuestSerializer()

    class Meta:
        model = User
        fields = [
            'pk',
            'is_active',
            'email',
            'user_type',
            'last_login',
            'created_at',
            'updated_at',
            'guest',
        ]

    def validate_email(self, value):
        """
        Сюда приходит значение одно и его валидируем
        Обязательно в формате validate_{field}
        """
        return value
        pass

    def validate(self, attrs):
        """
        Здесь можно реализовывать кастомную валидацию приходящих полей
        """
        return super().validate(attrs)


class UserRegistrationSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('email', 'password')

    def validate_email(self, email):
        validate_email_true(email=email)
        return email

    def create(self, validated_data):
        email = validated_data.get('email', None)
        password = validated_data.get('password', None)
        user = UserService.registrate(
            email=email,
            password=password,
        )
        refresh = TokenObtainPairSerializer.get_token(user)
        self._tokens = {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }
        return user

    def to_representation(self, instance):
        context: dict = {
            'user': {
                'id': instance.pk,
                'email': instance.email,
            }
        }
        tokens = getattr(self, '_tokens', {})
        context.update(tokens)

        return context


class UserProfileSerializer(serializers.ModelSerializer):
    guest = GuestProfileSerializer(required=False, allow_null=True)
    new_email = serializers.CharField(required=False, allow_null=True, write_only=True)

    class Meta:
        model = User
        fields = [
            'email',
            'new_email',
            'created_at',
            'guest',
        ]

        read_only_fields = ['email', 'created_at']

    def update(self, instance, validated_data):
        guest_data = validated_data.pop('guest', None)
        new_email = validated_data.pop('new_email', None)
        if guest_data:
            instance = GuestService.update_info(user=instance, data=guest_data)
        if new_email:
            instance = UserService.update_email(user=instance, new_email=new_email)

        return instance
