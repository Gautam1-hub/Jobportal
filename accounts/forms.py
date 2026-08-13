from django import forms
from django.contrib.auth.models import User
from .models import Profile


class RegisterForm(forms.Form):

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Choose a username'
            }
        )
    )

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Enter your email'
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Create a password'
            }
        )
    )

    role = forms.ChoiceField(
        choices=[
            ('jobseeker', 'Job Seeker'),
            ('employer', 'Employer'),
        ],
        widget=forms.Select(
            attrs={
                'class': 'form-select form-select-lg'
            }
        )
    )
    
class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            'phone',
            'skills',
            'education',
            'experience',
            'resume',
        ]

        widgets = {

            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your phone number'
                }
            ),

            'skills': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'e.g. Python, Django, SQL, Power BI...'
                }
            ),

            'education': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Enter your educational qualification'
                }
            ),

            'experience': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Describe your experience or internship'
                }
            ),

            'resume': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control'
                }
            ),
        }  