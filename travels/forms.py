from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Review, UserProfile, Country

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        label="Логин",
        max_length=150,
        help_text='',
    )
    password2 = forms.CharField(
        label="Повторите пароль",
        widget=forms.PasswordInput,
        strip=False,
        help_text='',
    )
    email = forms.EmailField(required=True, help_text='')
    remember_me = forms.BooleanField(required=False, label="Запомнить меня")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, f"★{i}") for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4}),
        }

class ProfileSettingsForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['bio', 'avatar']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }

class TourSearchForm(forms.Form):
    country = forms.ModelChoiceField(queryset=Country.objects.all(), required=False)
    min_price = forms.DecimalField(min_value=0, required=False)
    max_price = forms.DecimalField(min_value=0, required=False)
    has_photo = forms.BooleanField(required=False, label="Только с фото")