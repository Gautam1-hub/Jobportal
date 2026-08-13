from django import forms
from .models import Company,Job


from django import forms
from .models import Company, Job


class CompanyForm(forms.ModelForm):

    class Meta:

        model = Company

        fields = [
            'name',
            'description',
            'website',
            'location',
        ]

        widgets = {

            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter company name'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Tell job seekers about your company...'
                }
            ),

            'website': forms.URLInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'https://example.com'
                }
            ),

            'location': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Mohali, Punjab'
                }
            ),

        }
 
class JobForm(forms.ModelForm):

    class Meta:

        model = Job

        fields = [
            'company',
            'category',
            'title',
            'description',
            'location',
            'salary',
            'job_type',
            'requirements',
            'is_active',
        ]

        widgets = {

            'company': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'category': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Python Django Developer'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Describe the job responsibilities...'
                }
            ),

            'location': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Mohali, Punjab'
                }
            ),

            'salary': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. 40000'
                }
            ),

            'job_type': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'requirements': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'e.g. Python, Django, SQL, Git...'
                }
            ),

            'is_active': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
        }