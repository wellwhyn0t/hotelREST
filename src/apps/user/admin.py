from django.contrib import admin

from apps.user.models import Guest, User

# Register your models here.
admin.site.register(User)
admin.site.register(Guest)
