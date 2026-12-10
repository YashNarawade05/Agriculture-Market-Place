from django.db import models
from django.contrib.auth.models import User

class Equipment(models.Model):
    LISTING_CHOICES = [('sale', 'For Sale'), ('rent', 'For Rent'), ('both', 'For Sale and Rent')]
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='equipment_listings')
    name = models.CharField(max_length=120)
    category = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text='Sale price')
    rent_per_day = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text='Rental price per day')
    listing_type = models.CharField(max_length=10, choices=LISTING_CHOICES, default='both')
    location = models.CharField(max_length=150, blank=True)
    owner_phone = models.CharField(max_length=20, blank=True, help_text='Owner contact number')
    photo = models.FileField(upload_to='equipment_photos/', blank=True, null=True, help_text='Equipment photo')
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class EquipmentRequest(models.Model):
    TYPE_CHOICES = [('buy', 'Buy'), ('rent', 'Rent')]
    STATUS_CHOICES = [('pending', 'Pending'), ('accepted', 'Accepted'), ('rejected', 'Rejected')]
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='requests')
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='equipment_requests')
    request_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    message = models.CharField(max_length=300, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('equipment', 'requester', 'request_type')

    def __str__(self):
        return f'{self.requester} - {self.request_type} - {self.equipment}'
