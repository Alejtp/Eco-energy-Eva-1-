
from django.contrib import admin
from .models import Organization, Category, Zone, Device, Measurement, Alert

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('id','name','created_at','deleted_at')
    search_fields = ('name',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name','organization','created_at','deleted_at')
    list_filter = ('organization',)

@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ('id','name','organization','created_at','deleted_at')
    list_filter = ('organization',)

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ('id','name','category','zone','organization','created_at','deleted_at')
    list_filter = ('organization','category','zone')

@admin.register(Measurement)
class MeasurementAdmin(admin.ModelAdmin):
    list_display = ('id','device','organization','value','measured_at')
    list_filter = ('organization','device')

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('id','device','organization','severity','message','triggered_at')
    list_filter = ('organization','severity')
