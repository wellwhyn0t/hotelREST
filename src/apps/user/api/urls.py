from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

from apps.user.api.routers import router
from apps.user.api.views.user import UserProfileAPIView, UserRegistrationCreateAPIView

app_name = 'user-api'


urlpatterns = [
    # роутеры
    path('', include(router.urls)),
    # кастомки
    path(
        'profile/registrate/',
        view=UserRegistrationCreateAPIView.as_view(),
        name='profile_register',
    ),
    path(
        'profile/me/',
        view=UserProfileAPIView.as_view(),
        name='profile_me',
    ),
    # встроенные
    path(
        'profile/login/',
        view=TokenObtainPairView.as_view(),
        name='token_obtain_pair',
    ),
    path(
        'profile/refresh/',
        view=TokenRefreshView.as_view(),
        name='token_refresh',
    ),
    path(
        'profile/verify/',
        view=TokenVerifyView.as_view(),
        name='token_verify',
    ),
]
