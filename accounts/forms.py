from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    error_messages = {
        'password_mismatch': 'Sifreler uygun gelmir. Zəhmət olmasa eyni sifreni tekrar yazin.',
    }

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if 'username' in self.fields:
            self.fields['username'].label = 'Istifadəçi adı'
            self.fields['username'].help_text = ''
            self.fields['username'].error_messages['required'] = 'Bu xana məcburidir.'
            self.fields['username'].error_messages['invalid'] = 'Duzgun istifadəçi adı daxil edin.'

        if 'email' in self.fields:
            self.fields['email'].label = 'Email'
            self.fields['email'].required = False

        if 'password1' in self.fields:
            self.fields['password1'].label = 'Sifre'
            self.fields['password1'].help_text = ''
            self.fields['password1'].error_messages['required'] = 'Bu xana məcburidir.'

        if 'password2' in self.fields:
            self.fields['password2'].label = 'Sifreni tekrar yazin'
            self.fields['password2'].help_text = 'Tesdiq ucun eyni sifreni tekrar daxil edin.'
            self.fields['password2'].error_messages['required'] = 'Bu xana məcburidir.'


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
