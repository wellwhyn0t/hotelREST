from django.urls import path

from apps.user.views import UserAPIView

app_name = 'user'
urlpatterns = [
    path('api/users/', UserAPIView.as_view(), name='list'),
]
