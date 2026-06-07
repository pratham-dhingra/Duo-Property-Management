"""Tests for the public inquiry forms (Contact, Consultation, Maintenance).

Covers, per form:
* successful submission persists the model and redirects to thank-you
* invalid input re-renders the source page with form errors and does not persist
* GET on the submit endpoint is rejected (POST-only)
* status defaults and side-effects (e.g. emergency -> urgent priority)
"""
from django.test import Client, TestCase
from django.urls import reverse

from .forms import ConsultationForm, ContactForm, MaintenanceForm
from .models import ConsultationRequest, ContactInquiry, MaintenanceRequest


# ---------------------------------------------------------------- ContactForm
class ContactFormTests(TestCase):
    url = '/submit/contact/'

    def _valid_payload(self, **overrides):
        data = {
            'full_name': 'Jane Smith',
            'email': 'jane@example.com',
            'phone': '+1 555 0102024',
            'subject': 'Looking for management help',
            'message': 'We have a 12-unit building in Austin we want managed.',
        }
        data.update(overrides)
        return data

    def test_form_is_valid_with_required_fields(self):
        form = ContactForm(data=self._valid_payload())
        self.assertTrue(form.is_valid(), form.errors)

    def test_form_rejects_missing_required_fields(self):
        form = ContactForm(data={'full_name': '', 'email': '', 'message': ''})
        self.assertFalse(form.is_valid())
        self.assertIn('full_name', form.errors)
        self.assertIn('email', form.errors)
        self.assertIn('message', form.errors)

    def test_form_rejects_invalid_email(self):
        form = ContactForm(data=self._valid_payload(email='not-an-email'))
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_successful_submission_persists_and_redirects(self):
        response = self.client.post(self.url, self._valid_payload())
        self.assertRedirects(response, reverse('inquiries:thank_you'))
        self.assertEqual(ContactInquiry.objects.count(), 1)
        inq = ContactInquiry.objects.get()
        self.assertEqual(inq.full_name, 'Jane Smith')
        self.assertEqual(inq.email, 'jane@example.com')
        self.assertEqual(inq.status, ContactInquiry.STATUS_NEW)
        self.assertEqual(inq.priority, ContactInquiry.PRIORITY_NORMAL)

    def test_invalid_submission_does_not_persist(self):
        response = self.client.post(self.url, {
            'full_name': '',
            'email': 'bad',
            'message': '',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 0)
        self.assertContains(response, 'This field is required', status_code=200)

    def test_get_is_rejected(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 405)


# ----------------------------------------------------------- ConsultationForm
class ConsultationFormTests(TestCase):
    url = '/submit/consultation/'

    def _valid_payload(self, **overrides):
        data = {
            'full_name': 'David Chen',
            'email': 'david@example.com',
            'phone': '+1 555 0103030',
            'property_type': ConsultationRequest.PROPERTY_TYPE_APARTMENT,
            'property_size': '24 units',
            'city': 'Denver',
            'state': 'CO',
            'service_needed': 'Full management',
            'message': 'Looking to switch from a small local manager.',
        }
        data.update(overrides)
        return data

    def test_form_is_valid(self):
        form = ConsultationForm(data=self._valid_payload())
        self.assertTrue(form.is_valid(), form.errors)

    def test_form_rejects_invalid_property_type(self):
        form = ConsultationForm(data=self._valid_payload(property_type='spaceship'))
        self.assertFalse(form.is_valid())
        self.assertIn('property_type', form.errors)

    def test_form_rejects_missing_required_fields(self):
        form = ConsultationForm(data={})
        self.assertFalse(form.is_valid())
        for required in ('full_name', 'email', 'property_type',
                         'property_size', 'city', 'state', 'service_needed'):
            self.assertIn(required, form.errors)

    def test_successful_submission_persists_and_redirects(self):
        response = self.client.post(self.url, self._valid_payload())
        self.assertRedirects(response, reverse('inquiries:thank_you'))
        self.assertEqual(ConsultationRequest.objects.count(), 1)
        req = ConsultationRequest.objects.get()
        self.assertEqual(req.city, 'Denver')
        self.assertEqual(req.property_type,
                         ConsultationRequest.PROPERTY_TYPE_APARTMENT)
        self.assertEqual(req.status, ConsultationRequest.STATUS_NEW)

    def test_invalid_submission_does_not_persist(self):
        response = self.client.post(self.url, {'full_name': 'Only name'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ConsultationRequest.objects.count(), 0)

    def test_get_is_rejected(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)


# ------------------------------------------------------------ MaintenanceForm
class MaintenanceFormTests(TestCase):
    url = '/submit/maintenance/'

    def _valid_payload(self, **overrides):
        data = {
            'full_name': 'Tenant Tom',
            'email': 'tom@example.com',
            'phone': '+1 555 0104040',
            'property_address': '123 Main St, Austin, TX',
            'unit_number': '4B',
            'category': MaintenanceRequest.CATEGORY_PLUMBING,
            'description': 'Kitchen sink leaking under cabinet.',
            'preferred_access_time': 'Weekdays after 4 PM',
        }
        data.update(overrides)
        return data

    def test_form_is_valid(self):
        form = MaintenanceForm(data=self._valid_payload())
        self.assertTrue(form.is_valid(), form.errors)

    def test_form_rejects_missing_required_fields(self):
        form = MaintenanceForm(data={})
        self.assertFalse(form.is_valid())
        for required in ('full_name', 'email', 'property_address',
                         'description'):
            self.assertIn(required, form.errors)

    def test_successful_submission_persists_and_redirects(self):
        response = self.client.post(self.url, self._valid_payload())
        self.assertRedirects(response, reverse('inquiries:thank_you'))
        self.assertEqual(MaintenanceRequest.objects.count(), 1)
        req = MaintenanceRequest.objects.get()
        self.assertEqual(req.category, MaintenanceRequest.CATEGORY_PLUMBING)
        self.assertFalse(req.is_emergency)
        self.assertEqual(req.priority, MaintenanceRequest.PRIORITY_NORMAL)
        self.assertEqual(req.status, MaintenanceRequest.STATUS_NEW)

    def test_emergency_flag_escalates_priority(self):
        payload = self._valid_payload(is_emergency='on')
        response = self.client.post(self.url, payload)
        self.assertRedirects(response, reverse('inquiries:thank_you'))
        req = MaintenanceRequest.objects.get()
        self.assertTrue(req.is_emergency)
        self.assertEqual(req.priority, MaintenanceRequest.PRIORITY_URGENT)

    def test_invalid_submission_does_not_persist(self):
        response = self.client.post(self.url, {'full_name': 'No address'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(MaintenanceRequest.objects.count(), 0)

    def test_get_is_rejected(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)


# ----------------------------------------------------------- CSRF & thank-you
class InquiriesMiscTests(TestCase):
    def test_thank_you_page_renders(self):
        response = self.client.get(reverse('inquiries:thank_you'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Thank you')

    def test_csrf_protected_when_enforced(self):
        # The default test client disables CSRF; enforce it to verify protection.
        client = Client(enforce_csrf_checks=True)
        response = client.post('/submit/contact/', {
            'full_name': 'Jane',
            'email': 'jane@example.com',
            'message': 'Hello',
        })
        self.assertEqual(response.status_code, 403)

