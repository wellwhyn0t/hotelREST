# from apps.core.validators.utils.email import check_normal_email


# def auth_data(request):
#     """
#     данные для шаблонов
#     """
#     user = request.user
#     data = {
#         'is_auth': user.is_authenticated and check_normal_email(user.email),
#         'is_staff': user.is_staff if user.is_authenticated else False,
#         'is_superuser': user.is_superuser if user.is_authenticated else False,
#         'current_user': user if user.is_authenticated else None,
#         'is_full_info': all(
#             [
#                 user.first_name,
#                 user.last_name,
#                 user.phone,
#                 user.citizenship,
#             ]
#         )
#         if user.is_authenticated
#         else False,
#     }
#     return data
