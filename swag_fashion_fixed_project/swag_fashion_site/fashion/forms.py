from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class FeedbackForm(forms.Form):
    name = forms.CharField(
        label='Ваше имя',
        max_length=80,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    email = forms.EmailField(
        label='Электронная почта',
        widget=forms.EmailInput(attrs={'class': 'form-control'}),
    )
    style = forms.ChoiceField(
        label='Любимое направление',
        choices=[
            ('streetwear', 'Streetwear'),
            ('sport', 'Sport style'),
            ('dark', 'Dark fashion'),
            ('casual', 'Casual'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    rating = forms.ChoiceField(
        label='Оценка сайта',
        choices=[('5', '5'), ('4', '4'), ('3', '3')],
        widget=forms.RadioSelect,
    )
    wants_news = forms.BooleanField(
        label='Хочу получать новости о моде',
        required=False,
    )
    message = forms.CharField(
        label='Пожелания',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
    )


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label='Email', required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
