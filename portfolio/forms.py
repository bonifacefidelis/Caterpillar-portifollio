from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    ENQUIRY_CHOICES = [
        ('', '— Select —'),
        ('Job Opportunity', 'Job Opportunity'),
        ('Technical Discussion', 'Technical Discussion'),
        ('Contract / Project Work', 'Contract / Project Work'),
        ('Dealer Network Referral', 'Dealer Network Referral'),
        ('Other', 'Other'),
    ]

    enquiry_type = forms.ChoiceField(
        choices=ENQUIRY_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'company', 'email', 'enquiry_type', 'message']
        widgets = {
            'name':    forms.TextInput(attrs={'placeholder': 'e.g. Sarah Thompson'}),
            'company': forms.TextInput(attrs={'placeholder': 'e.g. Mantrac Kenya, Barloworld Cat...'}),
            'email':   forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'message': forms.Textarea(attrs={'placeholder': 'Tell me about the role or project...', 'rows': 5}),
        }
