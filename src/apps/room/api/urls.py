from django.urls import include, path

from apps.room.api.routers import router

app_name = 'room-api'


urlpatterns = [
    path('', include(router.urls)),
]
