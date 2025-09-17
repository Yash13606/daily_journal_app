from django import forms
from .models import JournalEntry


class JournalEntryForm(forms.ModelForm):
    """Form for creating and editing journal entries."""
    
    class Meta:
        model = JournalEntry
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter a title for your entry...',
                'maxlength': '200'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your thoughts here...',
                'rows': 10,
                'cols': 40
            })
        }
        labels = {
            'title': 'Title',
            'content': 'Content'
        }
