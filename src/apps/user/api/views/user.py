from rest_framework import viewsets

from apps.user.api.serializers.user import UserSerializer
from apps.user.models.user import User


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    ordering_fields = '__all__'
    permission_classes = []
