from rest_framework import generics

from apps.user.models import User
from apps.user.serializers import UserSerializer


class UserAPIView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
