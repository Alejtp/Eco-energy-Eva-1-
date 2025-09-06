
from django.urls import path
from energy import views
urlpatterns = [
    path('', views.alert_list, name='alert_list'),
]
