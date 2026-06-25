from django.contrib.auth.base_user import BaseUserManager
from django.db import models


class GuestQuerySet(models.QuerySet):
    pass


class GuestManager(models.Manager):
    def get_queryset(self):
        return GuestQuerySet(self.model, using=self.db)


class UserQuerySet(models.QuerySet):
    pass


class UserManager(BaseUserManager):
    def get_queryset(self):
        return UserQuerySet(self.model, using=self.db)

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Необходим email')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user


    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('user_type', 'admin')  # Теперь тип точно admin
        return self.create_user(email, password, **extra_fields)
