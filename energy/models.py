
from django.db import models
from django.contrib.auth.models import User

class TimeStampedSoftDeleteModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True

class Organization(TimeStampedSoftDeleteModel):
    name = models.CharField(max_length=150)
    def __str__(self):
        return self.name

class Category(TimeStampedSoftDeleteModel):
    name = models.CharField(max_length=100)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='categories')
    def __str__(self):
        return self.name

class Zone(TimeStampedSoftDeleteModel):
    name = models.CharField(max_length=100)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='zones')
    def __str__(self):
        return self.name

class Device(TimeStampedSoftDeleteModel):
    name = models.CharField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='devices')
    zone = models.ForeignKey(Zone, on_delete=models.SET_NULL, null=True, blank=True, related_name='devices')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='devices')
    def __str__(self):
        return self.name

class Measurement(TimeStampedSoftDeleteModel):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='measurements')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='measurements')
    value = models.DecimalField(max_digits=10, decimal_places=3)
    measured_at = models.DateTimeField()
    class Meta:
        ordering = ['-measured_at']

    def __str__(self):
        return f"{self.device.name} @ {self.measured_at:%Y-%m-%d %H:%M} => {self.value}"

class Alert(TimeStampedSoftDeleteModel):
    SEVERITY_CHOICES = [
        ('critical', 'Critical'),
        ('high', 'High'),
        ('medium', 'Medium'),
    ]
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='alerts')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='alerts')
    message = models.CharField(max_length=255)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    triggered_at = models.DateTimeField()

    class Meta:
        ordering = ['-triggered_at']

    def __str__(self):
        return f"{self.get_severity_display()} - {self.message}"
