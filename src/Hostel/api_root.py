from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse


@api_view(['GET'])
def api_root(request, format=None):
    return Response(
        {
            'users': reverse('user-api:user-list', request=request, format=format),
            'guests': reverse('user-api:guest-list', request=request, format=format),
            'rooms': reverse('room-api:room-list', request=request, format=format),
            'room-types': reverse(
                'room-api:room_type-list', request=request, format=format
            ),
            'bookings': reverse(
                'booking-api:booking-list', request=request, format=format
            ),
            'payments': reverse(
                'payment-api:payment-list', request=request, format=format
            ),
            'invoices': reverse(
                'payment-api:invoice-list', request=request, format=format
            ),
            'maintenance': reverse(
                'maintenance-api:maintenance-list', request=request, format=format
            ),
        }
    )
