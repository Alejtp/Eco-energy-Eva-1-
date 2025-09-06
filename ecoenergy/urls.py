
from django.contrib import admin
from django.urls import path, include
from energy import views as energy_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', energy_views.dashboard, name='dashboard'),
    path('devices/', include('energy.urls.devices')),
    path('measurements/', include('energy.urls.measurements')),
    path('alerts/', include('energy.urls.alerts')),
    path('', include('accounts.urls')),  # login, register, password reset
]
