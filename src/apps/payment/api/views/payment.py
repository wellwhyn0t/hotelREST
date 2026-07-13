
from rest_framework import viewsets

from apps.payment.models.payment import Payment


class PaymnetViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymnetSerializer
    permission_classes = []



