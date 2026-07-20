from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from apps.user.api.serializers.user import (
    UserProfileSerializer,
    UserRegistrationSerializer,
    UserSerializer,
)
from apps.user.permissions import IsOwnerOrStaff, IsStaffOrAdmin
from apps.user.selectors import UserSelector


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    ordering_fields = '__all__'
    permission_classes = [IsStaffOrAdmin]

    def get_queryset(self):
        queryset = UserSelector.get_all_profiles()
        return queryset


class UserRegistrationCreateAPIView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]


class UserProfileAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrStaff]

    def get_object(self):
        return UserSelector.get_profile_info(user=self.request.user)
