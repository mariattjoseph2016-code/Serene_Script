import logging
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import DiaryEntry, AccessRequest, UserProfile, Template, Font

logger = logging.getLogger(__name__)

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user

class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = ['title', 'content', 'is_public', 'template', 'font']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'template': forms.Select(attrs={'class': 'form-control'}),
            'font': forms.Select(attrs={'class': 'form-control'}),
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        # Check if user is premium
        is_premium = self.user and hasattr(self.user, 'userprofile') and self.user.userprofile.is_premium
        logger.info(f"DiaryEntryForm - User {self.user.username if self.user else 'None'} premium status: {is_premium}")
        
        # Start with default choices
        template_choices = [('default', 'Default Template')]
        font_choices = [('default', 'Default Font')]
        
        # Add templates and fonts from the database
        db_templates = Template.objects.all()
        db_fonts = Font.objects.all()
        
        # Add templates
        for template in db_templates:
            if template.name != 'default':  # Skip default as it's already added
                if not template.is_premium or is_premium:  # Only add premium templates for premium users
                    template_choices.append((template.name, template.name))
        
        # Add fonts
        for font in db_fonts:
            if font.name != 'default':  # Skip default as it's already added
                if not font.is_premium or is_premium:  # Only add premium fonts for premium users
                    font_choices.append((font.name, font.name))
        
        # Set the choices for the form fields
        self.fields['template'].choices = template_choices
        self.fields['font'].choices = font_choices
        
        # Log the available choices for debugging
        logger.info(f"DiaryEntryForm - Available templates: {template_choices}")
        logger.info(f"DiaryEntryForm - Available fonts: {font_choices}")

class AccessRequestForm(forms.ModelForm):
    class Meta:
        model = AccessRequest
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }

class ShareEntryForm(forms.Form):
    username = forms.CharField(max_length=150)
    expires_at = forms.DateTimeField(required=False, widget=forms.DateTimeInput(attrs={'type': 'datetime-local'})) 