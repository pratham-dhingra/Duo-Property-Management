"""Core page views (mostly TemplateView). All forms POST to the inquiries app."""
from django.http import HttpResponse
from django.views.generic import TemplateView

from blog.models import BlogPost
from inquiries.forms import ConsultationForm, ContactForm, MaintenanceForm
from inquiries.models import MaintenanceRequest
from properties.models import PropertyShowcase
from services.models import Service

from .models import FAQ, HeroStat, ProcessStep, TeamMember, Testimonial, WhyChooseUsPoint


def _default_testimonials():
    return [
        SimpleNamespace(
            full_name='Morgan Reed',
            role='Property Owner — 18 units, Dallas, TX',
            quote='Duo Property Management handles every maintenance request with speed and transparency — they are the partner we trust for our portfolio.',
            rating=5,
            photo=SimpleNamespace(url='https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?auto=format&fit=crop&w=800&q=80'),
        ),
        SimpleNamespace(
            full_name='Avery Patel',
            role='Real Estate Investor — Austin, TX',
            quote='Their team makes owning rentals simple by keeping tenants happy and providing monthly financial reports I can rely on.',
            rating=5,
            photo=SimpleNamespace(url='https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=800&q=80'),
        ),
        SimpleNamespace(
            full_name='Jamie Torres',
            role='Portfolio Manager — Charlotte, NC',
            quote='From inspections to rent collection, Duo’s communication is excellent and their operations are consistently proactive.',
            rating=5,
            photo=SimpleNamespace(url='https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=800&q=80'),
        ),
        SimpleNamespace(
            full_name='Samantha Lee',
            role='Property Owner — Phoenix, AZ',
            quote='Their vendor coordination and emergency response make owning multiple units feel effortless.',
            rating=5,
            photo=SimpleNamespace(url='https://images.unsplash.com/photo-1548095115-45697e88b0d2?auto=format&fit=crop&w=800&q=80'),
        ),
        SimpleNamespace(
            full_name='Michael Chen',
            role='Building Owner — Seattle, WA',
            quote='Duo delivered better occupancy and cleaner financial statements than any manager I’ve worked with before.',
            rating=5,
            photo=SimpleNamespace(url='https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=800&q=80'),
        ),
        SimpleNamespace(
            full_name='Natalie Brooks',
            role='Residential Investor — Orlando, FL',
            quote='Their team is professional, responsive, and truly understands how to manage rental properties well.',
            rating=5,
            photo=SimpleNamespace(url='https://images.unsplash.com/photo-1544723795-3fb6469f5b39?auto=format&fit=crop&w=800&q=80'),
        ),
    ]


class HomeView(TemplateView):
    template_name = 'pages/home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        testimonials = Testimonial.objects.filter(is_featured=True)[:9]

        ctx.update({
            'hero_stats': HeroStat.objects.filter(is_active=True),
            'services': Service.objects.filter(is_active=True, is_featured_home=True)[:6],
            'why_us_points': WhyChooseUsPoint.objects.all(),
            'process_steps': ProcessStep.objects.all(),
            'testimonials': testimonials,
            'featured_properties': PropertyShowcase.objects.filter(
                is_active=True, is_featured=True
            )[:3],
            'recent_posts': BlogPost.objects.filter(
                status=BlogPost.STATUS_PUBLISHED
            )[:3],
            'default_why_us_labels': [
                'Transparent communication',
                'Experienced management',
                'Fast maintenance support',
                'Owner-first approach',
                'Professional reporting',
            ],
        })
        return ctx


class AboutView(TemplateView):
    template_name = 'pages/about.html'

    timeline_items = [
        {'year': '2012', 'title': 'Founded',
         'description': 'Started managing our first 5-unit building in San Francisco.'},
        {'year': '2015', 'title': 'First 100 units',
         'description': 'Expanded across the Bay Area with a focus on multifamily buildings.'},
        {'year': '2018', 'title': 'Operations platform',
         'description': 'Launched our internal ops platform to streamline maintenance and reporting.'},
        {'year': '2021', 'title': 'National expansion',
         'description': 'Began managing properties across 8 states.'},
        {'year': '2024', 'title': '500+ units milestone',
         'description': 'Crossed 500 units under active management nationwide.'},
    ]

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update({
            'team_members': TeamMember.objects.filter(is_active=True),
            'hero_stats': HeroStat.objects.filter(is_active=True),
            'timeline_items': self.timeline_items,
        })
        return ctx


class OwnerResourcesView(TemplateView):
    template_name = 'pages/owner_resources.html'

    owner_benefits = [
        {'icon': 'chart-bar', 'title': 'Transparent reporting',
         'description': 'Monthly statements with full visibility into income, expenses and maintenance.'},
        {'icon': 'wrench', 'title': 'Fast maintenance',
         'description': 'A vetted vendor network and 24-hour response on standard work orders.'},
        {'icon': 'users', 'title': 'Tenant care',
         'description': 'Professional tenant communication that keeps your residents long-term.'},
        {'icon': 'shield', 'title': 'Compliance handled',
         'description': 'We stay on top of inspections, licenses and local regulations for you.'},
        {'icon': 'cash', 'title': 'Reliable rent collection',
         'description': 'Online payments, automated reminders and clear delinquency procedures.'},
        {'icon': 'file-text', 'title': 'Lease management',
         'description': 'Renewals, paperwork and rent-roll discipline — managed end to end.'},
    ]

    onboarding_steps = [
        {'title': 'Discovery call',
         'description': 'A 30-minute call to understand your property and management goals.'},
        {'title': 'Property walkthrough',
         'description': 'Our team inspects the property and creates an operational baseline.'},
        {'title': 'Plan & agreement',
         'description': 'We tailor a management plan, scope and pricing — clear and itemised.'},
        {'title': 'Go live',
         'description': 'Tenants are onboarded, vendors connected, and reporting begins.'},
    ]

    owner_docs = [
        ('Owner handbook', 'file-text'),
        ('Management agreement', 'clipboard'),
        ('Maintenance policy', 'wrench'),
        ('Vendor standards', 'shield'),
    ]

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['faqs'] = FAQ.objects.filter(
            is_active=True, audience__in=[FAQ.AUDIENCE_OWNER, FAQ.AUDIENCE_GENERAL]
        )
        ctx['owner_benefits'] = self.owner_benefits
        ctx['onboarding_steps'] = self.onboarding_steps
        ctx['owner_docs'] = self.owner_docs
        return ctx


class TenantSupportView(TemplateView):
    template_name = 'pages/tenant_support.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['faqs'] = FAQ.objects.filter(
            is_active=True, audience__in=[FAQ.AUDIENCE_TENANT, FAQ.AUDIENCE_GENERAL]
        )
        ctx['form'] = MaintenanceForm()
        return ctx


class RequestServiceView(TemplateView):
    """Dedicated page for requesting a specific service from the Services pages.

    The `service` query parameter (display name) is used to pre-select the
    `service_required` field on the form.
    """
    template_name = 'pages/request_service.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        service = self.request.GET.get('service')
        initial = {}
        # If the incoming `service` matches a display label (e.g. 'Property Maintenance')
        # find the corresponding internal choice key so the select field pre-selects.
        service_key = None
        if service:
            # Build label->key map from the model choices
            label_to_key = {label: key for key, label in MaintenanceRequest.SERVICE_CHOICES}
            service_key = label_to_key.get(service)
            if service_key:
                initial['service_required'] = service_key
        ctx['service_name'] = service
        ctx['form'] = MaintenanceForm(initial=initial)
        return ctx


class ContactView(TemplateView):
    template_name = 'pages/contact.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = ContactForm()
        return ctx


class ConsultationView(TemplateView):
    template_name = 'pages/consultation.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = ConsultationForm()
        return ctx


def robots_txt(request):
    lines = [
        'User-agent: *',
        'Disallow: /admin/',
        'Allow: /',
        f'Sitemap: {request.scheme}://{request.get_host()}/sitemap.xml',
    ]
    return HttpResponse('\n'.join(lines), content_type='text/plain')
