from apps.core.api.routers import AppsRouter
from apps.user.api.views.guest import GuestViewSet
from apps.user.api.views.user import UserViewSet

router = AppsRouter()
router.register(r'user', UserViewSet, basename='user')
router.register(r'guest', GuestViewSet, basename='guest')
