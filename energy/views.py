
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.utils import timezone
from .models import Device, Category, Zone, Measurement, Alert, Organization

def _user_org(request):
    # Simple org scoping: store org_id in session during registration/login
    org_id = request.session.get('org_id')
    return Organization.objects.filter(id=org_id).first()

@login_required
def dashboard(request):
    org = _user_org(request)
    # last 10 measurements
    latest_measurements = Measurement.objects.filter(organization=org).select_related('device').order_by('-measured_at')[:10]

    # devices by category / zone
    devices_by_category = Category.objects.filter(organization=org).annotate(total=Count('devices'))
    devices_by_zone = Zone.objects.filter(organization=org).annotate(total=Count('devices'))

    # alerts of the current week grouped by severity
    start_week = timezone.now().date() - timezone.timedelta(days=timezone.now().weekday())
    weekly_alerts = Alert.objects.filter(organization=org, triggered_at__date__gte=start_week)
    severity_counts = weekly_alerts.values('severity').annotate(total=Count('id'))
    severity_map = {{'critical':0,'high':0,'medium':0}}
    for row in severity_counts:
        severity_map[row['severity']] = row['total']
    recent_alerts = weekly_alerts.select_related('device').order_by('-triggered_at')[:5]

    context = {{
        'devices_by_category': devices_by_category,
        'devices_by_zone': devices_by_zone,
        'severity_map': severity_map,
        'latest_measurements': latest_measurements,
        'recent_alerts': recent_alerts,
    }}
    return render(request, 'energy/dashboard.html', context)

@login_required
def device_list(request):
    org = _user_org(request)
    category_id = request.GET.get('category')
    devices = Device.objects.filter(organization=org).select_related('category','zone')
    categories = Category.objects.filter(organization=org)
    if category_id:
        devices = devices.filter(category_id=category_id)
    context = {{'devices': devices, 'categories': categories, 'selected_category': category_id}}
    return render(request, 'energy/device_list.html', context)

@login_required
def device_detail(request, pk):
    org = _user_org(request)
    device = get_object_or_404(Device, pk=pk, organization=org)
    measurements = device.measurements.all().order_by('-measured_at')[:50]
    alerts = device.alerts.all().order_by('-triggered_at')[:50]
    return render(request, 'energy/device_detail.html', {{'device': device, 'measurements': measurements, 'alerts': alerts}})

@login_required
def measurement_list(request):
    org = _user_org(request)
    measurements = Measurement.objects.filter(organization=org).select_related('device').order_by('-measured_at')[:50]
    return render(request, 'energy/measurement_list.html', {{'measurements': measurements}})

@login_required
def alert_list(request):
    org = _user_org(request)
    alerts = Alert.objects.filter(organization=org).select_related('device').order_by('-triggered_at')[:50]
    return render(request, 'energy/alert_list.html', {{'alerts': alerts}})
