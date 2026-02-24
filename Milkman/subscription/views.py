from rest_framework import viewsets
from .models import Subscription
from .serializers import SubscriptionSerializer


class SubscriptionViewSet(viewsets.ModelViewSet):
    queryset = Subscription.objects.select_related('customer', 'product').all()
    serializer_class = SubscriptionSerializer
