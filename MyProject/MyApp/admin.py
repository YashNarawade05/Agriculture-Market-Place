from django.contrib import admin
from .models import Equipment, EquipmentRequest

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'listing_type', 'price', 'rent_per_day', 'available')
    list_filter = ('listing_type', 'available')
    search_fields = ('name', 'owner__username', 'location')

@admin.register(EquipmentRequest)
class EquipmentRequestAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'requester', 'request_type', 'status', 'created_at')
    list_filter = ('request_type', 'status')
