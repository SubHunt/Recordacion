from django import forms
from .models import RecordEntry, RecordImage


class RecordEntryForm(forms.ModelForm):
    """Form for creating a new RecordEntry"""

    class Meta:
        model = RecordEntry
        fields = ['title', 'description', 'preview_image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter record title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter record description'
            }),
            'preview_image': forms.FileInput(attrs={
                'class': 'form-control'
            })
        }


class RecordImageForm(forms.ModelForm):
    """Form for uploading additional images for a record"""

    class Meta:
        model = RecordImage
        fields = ['image']
        widgets = {
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            })
        }
