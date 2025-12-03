from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class StudentRegistrationForm(forms.ModelForm):
    name = forms.CharField(max_length=150, label="Name")
    phone = forms.CharField(max_length=20, label="Phone Number")
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Password",
        min_length=6,
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput,
        label="Confirm Password",
        min_length=6,
    )

    class Meta:
        model = User
        fields = ["name", "email", "phone", "password", "confirm_password"]

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise ValidationError("A user with this email already exists.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match.")
        return cleaned_data


class StudentLoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")


