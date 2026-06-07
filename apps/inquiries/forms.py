"""Django Forms for public-facing inquiry submissions.

Tailwind-friendly: each field receives the same base classes so templates can
render `{{ form.field }}` directly and still match the design system.
"""
from django import forms

from .models import ConsultationRequest, ContactInquiry, MaintenanceRequest

# Shared input styles — kept here so the design language stays consistent.
INPUT_CLS = (
    'w-full rounded-xl border border-border bg-white px-4 py-3 text-text '
    'placeholder:text-text-muted shadow-sm transition '
    'focus:border-secondary focus:outline-none focus:ring-2 focus:ring-secondary/30'
)
SELECT_CLS = INPUT_CLS + ' appearance-none pr-10'
TEXTAREA_CLS = INPUT_CLS + ' min-h-[140px] resize-y'
CHECKBOX_CLS = 'h-5 w-5 rounded border-border text-accent focus:ring-accent'


class TailwindFormMixin:
    """Apply consistent Tailwind classes + placeholders to every field."""

    placeholders: dict = {}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', CHECKBOX_CLS)
            elif isinstance(widget, forms.Select):
                widget.attrs.setdefault('class', SELECT_CLS)
            elif isinstance(widget, forms.Textarea):
                widget.attrs.setdefault('class', TEXTAREA_CLS)
            else:
                widget.attrs.setdefault('class', INPUT_CLS)
            if name in self.placeholders:
                widget.attrs.setdefault('placeholder', self.placeholders[name])


class ContactForm(TailwindFormMixin, forms.ModelForm):
    placeholders = {
        'full_name': 'Jane Smith',
        'email': 'you@example.com',
        'phone': '+1 (972) 878-4926',
        'subject': 'How can we help?',
        'message': 'Tell us a bit about your property and what you need…',
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['full_name'].widget.attrs['autocomplete'] = 'name'
        self.fields['email'].widget.attrs['autocomplete'] = 'email'
        self.fields['phone'].widget.attrs['autocomplete'] = 'tel'
        self.fields['subject'].widget.attrs['autocomplete'] = 'off'
        self.fields['message'].widget.attrs['autocomplete'] = 'off'

    class Meta:
        model = ContactInquiry
        fields = ['full_name', 'email', 'phone', 'subject', 'message']


class ConsultationForm(TailwindFormMixin, forms.ModelForm):
    placeholders = {
        'full_name': 'Jane Smith',
        'email': 'you@example.com',
        'phone': '+1 (972) 878-4926',
        'property_size': 'e.g. 12 units / 4,500 sqft',
        'city': 'Austin',
        'state': 'TX',
        'service_needed': 'e.g. Full management, tenant placement',
        'message': 'Anything else we should know?',
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['full_name'].widget.attrs['autocomplete'] = 'name'
        self.fields['email'].widget.attrs['autocomplete'] = 'email'
        self.fields['phone'].widget.attrs['autocomplete'] = 'tel'
        self.fields['property_type'].widget.attrs['autocomplete'] = 'off'
        self.fields['property_size'].widget.attrs['autocomplete'] = 'off'
        self.fields['city'].widget.attrs['autocomplete'] = 'address-level2'
        self.fields['state'].widget.attrs['autocomplete'] = 'address-level1'
        self.fields['service_needed'].widget.attrs['autocomplete'] = 'off'
        self.fields['message'].widget.attrs['autocomplete'] = 'off'

    class Meta:
        model = ConsultationRequest
        fields = [
            'full_name', 'email', 'phone',
            'property_type', 'property_size', 'city', 'state',
            'service_needed', 'message',
        ]


class MaintenanceForm(TailwindFormMixin, forms.ModelForm):
    placeholders = {
        'full_name': 'Your name',
        'email': 'you@example.com',
        'phone': '+1 (972) 878-4926',
        'property_address': '123 Main St, Austin, TX',
        'unit_number': 'Unit 4B',
        'description': 'Describe the issue in detail…',
        'preferred_access_time': 'e.g. Weekdays after 4 PM',
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add autocomplete attributes for browser form recognition
        self.fields['full_name'].widget.attrs['autocomplete'] = 'name'
        self.fields['email'].widget.attrs['autocomplete'] = 'email'
        self.fields['phone'].widget.attrs['autocomplete'] = 'tel'
        self.fields['property_address'].widget.attrs['autocomplete'] = 'street-address'
        self.fields['unit_number'].widget.attrs['autocomplete'] = 'address-line2'
        self.fields['category'].widget.attrs['autocomplete'] = 'off'
        self.fields['service_required'].widget.attrs['autocomplete'] = 'off'
        self.fields['description'].widget.attrs['autocomplete'] = 'off'
        self.fields['preferred_access_time'].widget.attrs['autocomplete'] = 'off'
        self.fields['is_emergency'].widget.attrs['autocomplete'] = 'off'

    class Meta:
        model = MaintenanceRequest
        fields = [
            'full_name', 'email', 'phone',
            'service_required',
            'property_address', 'unit_number',
            'category', 'is_emergency', 'description', 'preferred_access_time',
        ]
