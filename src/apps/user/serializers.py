from rest_framework import serializers

from apps.user.models import User


class UserSerializer(serializers.ModelSerializer):
    user_type = serializers.HiddenField(default=User.UserType.GUEST)
    class Meta:
        model = User
        fields = '__all__'
        # fields = [
        #     'email',
        #     'password',
        #     'user_type',
        # ]

