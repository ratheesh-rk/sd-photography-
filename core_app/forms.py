from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your full name',
            'required': True
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'your.email@example.com',
            'required': True
        })
    )
    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your phone number (optional)'
        })
    )
    wedding_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    service_required = forms.ChoiceField(
        choices=[
            ('', 'Select a service'),
            ('wedding-photography', 'Wedding Photography'),
            ('engagement-session', 'Engagement Session'),
            ('pre-wedding-shoot', 'Pre-Wedding Shoot'),
            ('portrait-session', 'Portrait Session'),
            ('destination-wedding', 'Destination Wedding'),
        ],
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    wedding_venue = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter venue name or location'
        })
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Tell us about your special day and any specific requirements...',
            'required': True
        })
    )
    
    # reCAPTCHA removed - not using captcha for now


    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name:
            # Remove any HTML tags and limit length
            import re
            name = re.sub(r'<[^>]*>', '', name)
            if len(name) > 100:
                raise forms.ValidationError("Name is too long.")
        return name
    
    def clean_message(self):
        message = self.cleaned_data.get('message')
        if message:
            # Remove any HTML tags and limit length
            import re
            message = re.sub(r'<[^>]*>', '', message)
            if len(message) > 2000:
                raise forms.ValidationError("Message is too long.")
        return message
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            # Basic phone number validation
            import re
            phone = re.sub(r'[^\d+\-\s()]', '', phone)
            if len(phone) > 20:
                raise forms.ValidationError("Phone number is too long.")
        return phone

    def clean(self):
        cleaned_data = super().clean()
        # Add any custom validation here
        return cleaned_data 