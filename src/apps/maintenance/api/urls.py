from django.urls import include, path

from apps.maintenance.api.routers import router

app_name = 'maintenance-api'


urlpatterns = [
    path('', include(router.urls)),
]
