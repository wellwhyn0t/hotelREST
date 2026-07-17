from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

from Hostel.api_root import api_root

v1 = 'api/v1/'
urlpatterns = [
    path('admin/', admin.site.urls),
    path(v1, api_root),
    # apps
    path(v1, include('apps.user.api.urls')),
    path(v1, include('apps.booking.api.urls')),
    path(v1, include('apps.payment.api.urls')),
    path(v1, include('apps.maintenance.api.urls')),
    path(v1, include('apps.room.api.urls')),
]


if settings.DEBUG:
    import debug_toolbar

    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
        path('api-auth/', include('rest_framework.urls')),
        path(v1 + 'schema/', SpectacularAPIView.as_view(), name='schema'),
        path(
            v1 + 'docs/',
            SpectacularSwaggerView.as_view(url_name='schema'),
            name='swagger-ui',
        ),
        path(
            v1 + 'redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'
        ),
    ] + urlpatterns
