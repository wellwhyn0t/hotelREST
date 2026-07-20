from django.contrib.auth import get_user_model


class UserSelector:
    @classmethod
    def get_profile_info(cls, user):
        """
        Возвращает полного пользователя по конкретному айди из юзера
        """
        User = get_user_model()  # noqa: N806
        return User.objects.with_guest().get(pk=user.pk)

    @classmethod
    def get_all_profiles(cls):
        """
        Возвращает список всех полных пользователей
        """
        User = get_user_model()  # noqa: N806
        return User.objects.with_guest()


# def get_all_users_info():
#     users = User.objects.select_related().all()
#     users_data = []
#     for user in users:
#         guest = getattr(user, 'guest', None)
#         user_data = {
#             'id': user.id,
#             'email': user.email,
#             'user_type': user.user_type,
#             'is_active': user.is_active,
#             'created_at': user.created_at,
#             'updated_at': user.updated_at,
#             'is_staff': user.is_staff,
#             'is_admin': user.is_admin,
#             'guest_info': None,
#         }
#         if guest:
#             user_data['guest_info'] = {
#                 'id': guest.id,
#                 'first_name': guest.first_name,
#                 'midle_name': guest.midle_name,
#                 'last_name': guest.last_name,
#                 'full_name': guest.full_name,
#                 'passport_info': guest.passport_info,
#                 'phone': guest.phone,
#                 'created_at': guest.created_at,
#                 'updated_at': guest.updated_at,
#             }
#         users_data.append(user_data)
#     return users_data
