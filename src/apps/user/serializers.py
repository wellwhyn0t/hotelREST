from rest_framework.serializers import ModelSerializer

from apps.user.models import User


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = (
            'pk',
            'email',
            'user_type',
            'updated_at',
        )
