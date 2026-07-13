from rest_framework import routers

from apps.user.api.views.guest import GuestViewSet
from apps.user.api.views.user import UserViewSet

router = routers.SimpleRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'guests', GuestViewSet, basename='guests')
