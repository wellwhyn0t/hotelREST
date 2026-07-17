from django.urls import include, path

from apps.payment.api.routers import router

app_name = 'payment-api'


urlpatterns = [
    path('', include(router.urls)),
]
