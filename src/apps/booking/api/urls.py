from django.urls import include, path

from apps.booking.api.routers import booking_room_router, router

app_name = 'booking-api'


urlpatterns = [
    path('', include(router.urls)),
    path('', include(booking_room_router.urls)),
]
