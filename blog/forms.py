from django import forms
from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta():
        model = User
        fields=('username','email','password1','password2')


from django import forms
from .models import Tweet

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['Heading','text', 'photo', 'field' ]
        widgets = {
            'Heading': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Give Heading here ',
                'rows': 2,
                'style': 'resize: none;',
            }),

            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'What’s happening?',
                'rows': 10,
                'style': 'resize: none;',
            }),
            'photo': forms.ClearableFileInput(attrs={
                'class': 'form-control mt-3',
            }),
            'field': forms.Select(attrs={
                'class': 'form-select mt-2',
            }),
        }
        labels = {
            'text': '',
            'photo': 'Attach a photo (optional)',
            'field': 'Category or topic',
        }
