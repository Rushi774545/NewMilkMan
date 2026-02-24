from django.contrib import admin
from .models import Subscription


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('customer', 'product', 'start_date', 'end_date', 'active')
    list_filter = ('active', 'start_date')
