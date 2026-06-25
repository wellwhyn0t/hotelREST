from django.core.exceptions import ValidationError
from django.utils import timezone
from django.utils.translation import gettext as _

MIN_BOOKING_DAYS = 1
MAX_BOOKING_DAYS = 30
MAX_FULL_BOOKING_DAYS = 366


def validate_phone_format(phone):
    """Валидатор формата телефона"""
    error = ValidationError('Длина номера некорректна')
    if not phone:
        return
    if len(phone) < 11:
        raise error
    phone = [symbol for symbol in phone.strip() if symbol.isdigit()]
    if len(phone) > 13 or len(phone) < 11:
        raise error


def unique_clean(email, instance=None):
    """Валидатор уникальности электронной почты"""
    from django.contrib.auth import get_user_model

    User = get_user_model()  # noqa: N806
    queryset = User.objects.filter(email=email)

    if instance is not None:
        queryset.exclude(instance)

    if queryset.exists():
        raise ValidationError('Такой email уже используется')


def validate_bookings_dates(check_in, check_out):
    errors = {}
    today = timezone.now().date()
    if not check_in:
        errors['check_in'] = _('Ошибка с датой въезда')
    if not check_out:
        errors['check_out'] = _('Ошибка с датой выезда')
    if not errors:
        if check_out <= check_in:
            errors['check_out'] = _('Дата выезда не может быть раньше чем дата въезда')

        if check_in < today:
            errors['check_in'] = _('Дата въезда не может быть раньше нынешнего времени')

        if (check_out - check_in).days < MIN_BOOKING_DAYS:
            errors['check_out'] = _(
                'Время бронирования не может быть меньше установленного'
            )

        if (check_out - check_in).days > MAX_BOOKING_DAYS:
            errors['check_in'] = _(
                'Время бронирования не может быть больше установленного'
            )

        if (check_in - today).days > MAX_FULL_BOOKING_DAYS:
            errors['check_in'] = _(
                'Бронирование не может быть совершенно позже установленного времени'
            )

    if errors:
        raise ValidationError(errors)


def validate_room_availability(pk, room, floor, check_in, check_out):
    from apps.booking.models import Booking

    if not room:
        raise ValidationError(_('Комната не выбрана!'))
    if floor and room.floor != floor:
        raise ValidationError(_('Этаж выбран неверно'))
    validate_bookings_dates(check_in, check_out)

    available_bookings = Booking.objects.filter(room=room, room__floor=floor)
    if pk is not None:
        available_bookings.exclude()
    trouble_check_in = available_bookings.filter(
        check_out__gt=check_in, check_out__lt=check_out
    ).exists()
    trouble_check_out = available_bookings.filter(
        check_in__lt=check_out, check_in__gt=check_in
    ).exists()
    conflicted_bookings = trouble_check_in or trouble_check_out
    if conflicted_bookings:
        raise ValidationError(
            _('Неверное бронирование! На выбранное время комната занята')
        )
