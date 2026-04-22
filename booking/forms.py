from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Reservation, Feedback


class RegisterForm(UserCreationForm):

    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class ReservationForm(forms.ModelForm):

    class Meta:
        model = Reservation

        fields = [
            'table',
            'booking_date',
            'booking_time',
            'guests'
        ]


class FeedbackForm(forms.ModelForm):

    class Meta:
        model = Feedback

        fields = ['rating', 'review']