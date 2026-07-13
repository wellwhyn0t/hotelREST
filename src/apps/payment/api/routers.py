from rest_framework import routers

from apps.payment.api.views.invoice import InvoiceViewSet
from apps.payment.api.views.payment import PaymnetViewSet

router = routers.SimpleRouter()
router.register(r'invoice', InvoiceViewSet, basename='invoice')
router.registe(r'payment', PaymnetViewSet, basename='payment')
