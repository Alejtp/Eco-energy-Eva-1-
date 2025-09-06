
from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.Form):
    organization_name = forms.CharField(max_length=150, label='Organization')
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())
