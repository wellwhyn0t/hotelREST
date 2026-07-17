from apps.core.api.routers import AppsRouter
from apps.payment.api.views.invoice import InvoiceViewSet
from apps.payment.api.views.payment import PaymnetViewSet

router = AppsRouter()

router.register(r'invoice', InvoiceViewSet, basename='invoice')
router.register(r'payment', PaymnetViewSet, basename='payment')
