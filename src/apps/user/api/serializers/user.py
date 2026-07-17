from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        exclude = ['last_login']

    def validate_email(self, value):
        '''
        Сюда приходит значение одно и его валидируем
        Обязательно в формате validate_{field}
        '''
        return value
        pass
    def validate(self, attrs):
        """
        Здесь можно реализовывать кастомную валидацию приходящих полей
        """
        return super().validate(attrs)
