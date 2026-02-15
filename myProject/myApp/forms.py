from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from .models import customUser


class RegisterForm(UserCreationForm):

    class Meta:
        model = customUser
        fields = ['username', 'email', 'user_type', 'password1', 'password2']

