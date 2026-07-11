from django.urls import include, path
from rest_framework import routers
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

from apps.user.views import UserViewSet

app_name = 'user'


router = routers.SimpleRouter()
router.register(r'userset', UserViewSet, basename='user')


urlpatterns = [
    path('', include(router.urls)),
    path(
        'token/',
        view=TokenObtainPairView.as_view(),
        name='token_obtain_pair',
    ),
    path(
        'token/refresh/',
        view=TokenRefreshView.as_view(),
        name='token_refresh',
    ),
    path(
        'token/verify/',
        view=TokenVerifyView.as_view(),
        name='token_verify',
    ),
    # path(
    #     'api/v1/list/',
    #     UserAPIList.as_view(),
    #     name='list',
    # ),
    # path(
    #     route='api/v1/<int:pk>/',
    #     view=UserViewSet.as_view({'put': 'partial_update'}),
    #     name='update',
    # ),
    # path(
    #     'api/v1/retrive/<int:pk>/',
    #     UserViewSet.as_view({'get': 'retrieve'}),
    #     name='retrieve',
    # ),
]
