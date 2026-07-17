from django.urls import include, path

from apps.booking.api.routers import router

app_name = 'booking-api'


urlpatterns = [
    path('', include(router.urls)),
]
