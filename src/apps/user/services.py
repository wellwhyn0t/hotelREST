from django.contrib.auth import get_user_model
from django.db import transaction

from apps.user.models.guest import Guest
from apps.user.selectors import UserSelector


class UserService:
    @classmethod
    @transaction.atomic
    def registrate(cls, email: str, password: str):
        """
        Регистрация пользователя с авто-созданием гостевого профиля
        """
        User = get_user_model()

        user = User.objects.create_user(
            email=email, password=password, user_type=User.UserType.GUEST
        )
        Guest.objects.create(user=user)
        return user

    @classmethod
    @transaction.atomic
    def update_email(cls, user: str, new_email: str):
        """
        Обновление эл. почты, возвращает полного обновленного пользователя
        """
        user.email = new_email
        user.save()
        return UserSelector.get_profile_info(user)


class GuestService:
    @classmethod
    @transaction.atomic
    def update_info(cls, user, data: dict):
        """
        Обновление гостевой информации, возвращает полную обновленную информацию
        """

        guest = user.guest
        for field, value in data.items():
            setattr(guest, field, value)

        guest.save()
        return UserSelector.get_profile_info(user=user)
