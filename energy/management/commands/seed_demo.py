
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from energy.models import Organization, Category, Zone, Device, Measurement, Alert
from random import randint, choice
from decimal import Decimal
from datetime import timedelta

class Command(BaseCommand):
    help = 'Seed demo data: org, user, categories, zones, devices, measurements, alerts.'

    def handle(self, *args, **kwargs):
        org, _ = Organization.objects.get_or_create(name='DemoOrg')
        if not User.objects.filter(username='demo').exists():
            User.objects.create_user('demo', password='demo1234')
        cats = [Category.objects.get_or_create(name=n, organization=org)[0] for n in ['HVAC','Lighting','Machinery']]
        zones = [Zone.objects.get_or_create(name=n, organization=org)[0] for n in ['North','South','Central']]
        devices = []
        for i in range(1, 11):
            devices.append(Device.objects.get_or_create(
                name=f'Device {i}', category=choice(cats), zone=choice(zones), organization=org
            )[0])

        # Measurements (last 7 days)
        now = timezone.now()
        Measurement.objects.filter(organization=org).delete()
        for d in devices:
            for j in range(20):
                t = now - timedelta(hours=randint(0, 7*24))
                Measurement.objects.create(device=d, organization=org, value=Decimal(randint(10,500))/10, measured_at=t)

        # Alerts (this week)
        Alert.objects.filter(organization=org).delete()
        for _ in range(8):
            d = choice(devices)
            sev = choice(['critical','high','medium'])
            t = now - timedelta(hours=randint(0, 5*24))
            Alert.objects.create(device=d, organization=org, severity=sev, message=f'{sev.title()} usage detected', triggered_at=t)

        self.stdout.write(self.style.SUCCESS('Demo data seeded. Username: demo / Password: demo1234'))
