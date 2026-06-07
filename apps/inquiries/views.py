"""Submission handlers for inbound forms — POST-only, validate, persist, redirect."""
from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import ConsultationForm, ContactForm, MaintenanceForm
from .models import MaintenanceRequest


def _handle_submission(request, form_class, success_label, fallback_url):
    """Shared submission flow: validate -> save -> message -> redirect."""
    data = request.POST.copy()
    form = form_class(data)
    
    if form.is_valid():
        form.save()
        messages.success(
            request,
            f'Thanks — your {success_label} has been received. '
            f'Our team will respond within one business day.',
        )
        return redirect(reverse('inquiries:thank_you'))

    # Re-render the originating page with errors.
    template_map = {
        ContactForm: 'pages/contact.html',
        ConsultationForm: 'pages/consultation.html',
    }
    template = template_map[form_class]
    messages.error(request, 'Please fix the highlighted fields and try again.')
    return render(request, template, {'form': form})


@require_POST
def submit_contact(request):
    return _handle_submission(request, ContactForm, 'message', 'core:contact')


@require_POST
def submit_consultation(request):
    return _handle_submission(
        request, ConsultationForm, 'consultation request', 'core:consultation'
    )


@require_POST
def submit_maintenance(request):
    """Handle maintenance request submission with proper error handling."""
    import sys
    
    # Normalize incoming choice labels to internal keys for robustness.
    data = request.POST.copy()

    service_submitted = data.get('service_required')
    if service_submitted:
        service_keys = [k for k, _ in MaintenanceRequest.SERVICE_CHOICES]
        service_labels_to_keys = {label: key for key, label in MaintenanceRequest.SERVICE_CHOICES}
        if service_submitted not in service_keys and service_submitted in service_labels_to_keys:
            data['service_required'] = service_labels_to_keys[service_submitted]

    category_submitted = data.get('category')
    if category_submitted:
        category_keys = [k for k, _ in MaintenanceRequest.CATEGORY_CHOICES]
        category_labels_to_keys = {label: key for key, label in MaintenanceRequest.CATEGORY_CHOICES}
        if category_submitted not in category_keys and category_submitted in category_labels_to_keys:
            data['category'] = category_labels_to_keys[category_submitted]

    form = MaintenanceForm(data)
    
    # Log validation errors for debugging
    if not form.is_valid():
        print(f'\n=== MAINTENANCE FORM VALIDATION ERROR ===', file=sys.stderr)
        print(f'Form errors: {form.errors.as_json()}', file=sys.stderr)
        print(f'Bound data keys: {list(data.keys())}', file=sys.stderr)
        for field_name in form.fields:
            value = data.get(field_name, 'NOT_PROVIDED')
            print(f'  {field_name}: {repr(value)[:100]}', file=sys.stderr)

    if form.is_valid():
        form.save()
        messages.success(
            request,
            f'Thanks — your maintenance request has been received. '
            f'Our team will respond within one business day.',
        )
        return redirect(reverse('inquiries:thank_you'))

    # Determine which template to render based on the referer or hidden context field
    referer = request.META.get('HTTP_REFERER', '')
    service_name = request.POST.get('service_context', '')  # From hidden field
    
    if 'request-service' in referer or service_name:
        template = 'pages/request_service.html'
        context = {'form': form, 'service_name': service_name}
    else:
        template = 'pages/tenant_support.html'
        context = {'form': form}
    
    messages.error(request, 'Please fix the highlighted fields and try again.')
    return render(request, template, context)



def thank_you(request):
    return render(request, 'pages/thank_you.html')
