
from rest_framework import viewsets

from apps.payment.api.serializers.invoice import InvoiceSerializer
from apps.payment.models.invoice import Invoice


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = []



