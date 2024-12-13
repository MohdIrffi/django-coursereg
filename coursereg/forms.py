from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class StaffForm(UserCreationForm):
    class Meta:
        model = staff
        