"""Populate the database with sample content for demos and local development.

Idempotent: safe to run multiple times — uses get_or_create / update_or_create.
Usage:
    python manage.py seed_demo
"""
from django.core.management.base import BaseCommand
from django.utils import timezone

from blog.models import BlogPost
from core.models import (
    FAQ,
    BlogCategory,
    HeroStat,
    ProcessStep,
    SEOSettings,
    SiteSettings,
    TeamMember,
    Testimonial,
    WhyChooseUsPoint,
)
from properties.models import PropertyShowcase
from services.models import Service


class Command(BaseCommand):
    help = 'Populate the database with sample property management content.'

    def handle(self, *args, **opts):
        self.stdout.write(self.style.MIGRATE_HEADING('Seeding sample content...'))
        SiteSettings.load()
        self._stats()
        self._services()
        self._why_us()
        self._process()
        self._testimonials()
        self._team()
        self._faqs()
        self._properties()
        self._blog()
        self._seo()
        self.stdout.write(self.style.SUCCESS('✓ Done. Sample content is ready.'))

    # ------------------------------------------------------------------ stats
    def _stats(self):
        rows = [
            ('500+', 'Units Managed', 'building', 0),
            ('12+',  'Years Experience', 'shield', 1),
            ('15k+', 'Maintenance Requests Resolved', 'wrench', 2),
            ('98%',  'Occupancy Rate', 'chart-bar', 3),
        ]
        for value, label, icon, order in rows:
            HeroStat.objects.update_or_create(
                label=label,
                defaults={'value': value, 'icon': icon, 'order': order, 'is_active': True},
            )

    # ---------------------------------------------------------------- services
    def _services(self):
        items = [
            ('Property Maintenance', 'wrench',
             'Preventive maintenance, repairs and 24/7 emergency response — handled by a vetted vendor network.',
             'We coordinate every repair, scheduled inspection and seasonal maintenance task so your buildings stay in great condition all year.',
             ['24-hour emergency response', 'Vetted vendor network', 'Preventive maintenance schedules', 'Quality-assurance follow-ups'],
             ['Tenant submits request', 'We triage & dispatch', 'Vendor completes work', 'Follow-up & sign-off']),
            ('Tenant Management', 'users',
             'Tenant screening, onboarding, communication and renewals — done with care and consistency.',
             'From the first application to lease renewal, we run a tenant experience that protects your property and keeps residents long-term.',
             ['Background & credit screening', 'Lease signing & onboarding', 'Day-to-day communication', 'Renewals & turnover'],
             ['Screen applicants', 'Onboard & sign lease', 'Manage day-to-day', 'Handle renewal or move-out']),
            ('Rent Collection', 'cash',
             'Reliable online rent collection with automated reminders and clear delinquency procedures.',
             'Tenants pay online with auto-pay options; we handle reminders, late fees and any delinquency process — you get a single monthly statement.',
             ['Online payments & auto-pay', 'Automated reminders', 'Delinquency handling', 'Direct deposit to owners'],
             ['Tenant pays online', 'We reconcile', 'We follow up on late payments', 'You receive your statement']),
            ('Property Inspections', 'clipboard',
             'Scheduled move-in, move-out, and seasonal inspections with detailed photo reports.',
             'Regular inspections protect your asset. We document everything, flag risks early and share photo-rich reports.',
             ['Move-in / move-out reports', 'Quarterly walk-throughs', 'Photo documentation', 'Issue tracking & follow-up'],
             ['Schedule inspection', 'Walk the property', 'Document & report', 'Plan corrective work']),
            ('Lease Management', 'file-text',
             'Lease drafting, renewals and compliance — kept airtight and up to date with local regulations.',
             'We draft leases that protect owners, comply with state and local laws, and keep renewal cycles predictable.',
             ['Lease drafting & customization', 'Renewals & rent increases', 'Compliance reviews', 'Document storage'],
             ['Draft or update lease', 'Tenant signs', 'Track renewal date', 'Renew or transition']),
            ('Financial Reporting', 'chart-bar',
             'Monthly statements, year-end summaries and owner portals with full transparency.',
             "Owners see everything: income, expenses, maintenance costs and tax-ready year-end reports — anytime, from one dashboard.",
             ['Monthly P&L statements', 'Owner portal access', 'Year-end tax summaries', 'Budget tracking'],
             ['Capture all transactions', 'Reconcile monthly', 'Publish statement', 'Year-end roll-up']),
            ('Emergency Support', 'shield',
             '24/7 emergency line for tenants and owners — with on-call dispatch and follow-through.',
             'A real human answers every emergency call, triages the issue, and dispatches the right vendor immediately.',
             ['24/7 live dispatch', 'Trained first responders', 'Insurance coordination', 'Owner notifications'],
             ['Tenant calls', 'We triage', 'Dispatch immediately', 'Notify owner & follow up']),
            ('Vendor Coordination', 'truck',
             'A vetted, insured network of contractors managed centrally — better pricing, consistent quality.',
             'We pre-qualify every vendor, track performance, and negotiate volume pricing across the portfolio.',
             ['Pre-qualified vendor network', 'Volume pricing', 'Insurance verification', 'Performance scoring'],
             ['Vet & onboard vendor', 'Assign work', 'Track quality', 'Renew or replace']),
        ]
        for i, (title, icon, short, full, benefits, process) in enumerate(items):
            Service.objects.update_or_create(
                title=title,
                defaults={
                    'icon': icon,
                    'short_description': short,
                    'description': full,
                    'benefits': '\n'.join(benefits),
                    'process_steps': '\n'.join(process),
                    'order': i,
                    'is_featured_home': i < 6,
                    'is_active': True,
                },
            )

    # ----------------------------------------------------------------- why-us
    def _why_us(self):
        points = [
            ('Transparent communication', 'chart-bar',
             'Monthly reporting, real-time updates and a real human who knows your portfolio.'),
            ('Experienced management', 'users',
             '12+ years operating residential, commercial and mixed-use properties.'),
            ('Fast maintenance support', 'wrench',
             'Most maintenance requests acknowledged in under 4 hours, resolved within 48.'),
            ('Owner-first approach', 'shield',
             "We optimise for long-term asset value — not short-term fees."),
            ('Professional reporting', 'file-text',
             'Tax-ready, accountant-friendly statements every month.'),
        ]
        for i, (title, icon, desc) in enumerate(points):
            WhyChooseUsPoint.objects.update_or_create(
                title=title,
                defaults={'icon': icon, 'description': desc, 'order': i},
            )

    # --------------------------------------------------------------- process
    def _process(self):
        steps = [
            ('Property Evaluation',
             'We walk the property, understand your goals, and produce an operational baseline.'),
            ('Tenant Coordination',
             'We handle screening, onboarding, lease signing and ongoing communication.'),
            ('Maintenance & Operations',
             'Day-to-day operations, vendor management and inspections — run by our ops team.'),
            ('Reporting & Support',
             'Monthly statements, owner portal access and quick answers when you need them.'),
        ]
        for i, (title, desc) in enumerate(steps, start=1):
            ProcessStep.objects.update_or_create(
                order=i,
                defaults={'title': title, 'description': desc},
            )

    # ----------------------------------------------------------- testimonials
    def _testimonials(self):
        rows = [
            ('Sarah Mitchell', 'Owner — 12-unit building, Austin TX',
             "Duo took over a building that was bleeding money. Within 6 months occupancy was at 100% and "
             "I finally trusted my monthly statements. The team communicates better than any manager I've worked with.", 5),
            ('David Chen', 'Owner — 4 single-family homes, Denver CO',
             "I was managing my rentals myself for years. Switching to Duo was the best operational decision "
             "I've made — the maintenance turnaround alone has saved me weeks of stress.", 5),
            ('Priya Raman', 'Owner — Mixed-use, Seattle WA',
             "Their financial reporting is a different league. My accountant actually thanked me for switching managers.", 5),
            ('Marcus Bell', 'Owner — 30-unit apartment, Phoenix AZ',
             "Tenants love them. Vacancy dropped, complaints disappeared, and I haven't fielded a 2 AM call in two years.", 5),
            ('Olivia Grant', 'Portfolio Owner — 20-unit student housing, Nashville TN',
             "Duo’s preventive maintenance program has kept our properties cleaner and our tenants happier. Their team is always on top of the details.", 5),
            ('Ethan Price', 'Investor — 14 duplexes, Raleigh NC',
             "Rent collection is reliable, reporting is easy to understand, and the owner support team is fast to answer questions.", 5),
        ]
        for i, (name, role, quote, rating) in enumerate(rows):
            Testimonial.objects.update_or_create(
                full_name=name,
                defaults={'role': role, 'quote': quote, 'rating': rating,
                          'order': i, 'is_featured': True},
            )

    # ------------------------------------------------------------------ team
    def _team(self):
        team = [
            ('Jordan Whitley', 'Founder & CEO', 'Property operator with 15+ years across multifamily and commercial portfolios.'),
            ('Maya Alvarez', 'Head of Operations', 'Runs the day-to-day across the portfolio — and answers her email at 7 AM.'),
            ('Daniel Park', 'Director of Maintenance', 'Leads the in-house and vendor network, with a focus on response speed.'),
            ('Elena Russo', 'Head of Owner Success', 'Your primary point of contact — and the person who makes sure reports actually make sense.'),
        ]
        for i, (name, role, bio) in enumerate(team):
            TeamMember.objects.update_or_create(
                full_name=name,
                defaults={'role': role, 'bio': bio, 'order': i, 'is_active': True},
            )

    # ------------------------------------------------------------------ faqs
    def _faqs(self):
        owner_faqs = [
            ('How are management fees structured?',
             'We charge a transparent percentage of collected rent plus a fixed onboarding fee. No hidden charges, no surprise line items — every fee is itemised in your agreement.'),
            ('What happens if a tenant stops paying rent?',
             "We follow a documented delinquency process: reminders, formal notices, and — if necessary — legal coordination. We keep you informed at every step and act in your best interest."),
            ('How quickly can you onboard my property?',
             'Most properties go live within 2–3 weeks of signing — including tenant communication, vendor connections and reporting setup.'),
            ('Do you handle properties out of state?',
             'Yes. We currently operate across multiple states with local on-the-ground teams in our core markets.'),
        ]
        for i, (q, a) in enumerate(owner_faqs):
            FAQ.objects.update_or_create(
                question=q,
                defaults={'answer': a, 'audience': FAQ.AUDIENCE_OWNER, 'order': i, 'is_active': True},
            )
        tenant_faqs = [
            ('How do I submit a maintenance request?',
             'Use the form on our Tenant Support page. For emergencies, also call our 24/7 emergency line.'),
            ('When is rent considered late?',
             "Rent is due on the 1st and considered late after the grace period stated in your lease. Late fees follow your lease terms."),
            ('How do I pay rent online?',
             'You can pay via our tenant portal using ACH or card. Auto-pay is the easiest option.'),
            ('What counts as an emergency maintenance issue?',
             'Anything affecting safety, security, or causing major property damage — water leaks, gas leaks, no heat in winter, electrical issues, etc.'),
        ]
        for i, (q, a) in enumerate(tenant_faqs):
            FAQ.objects.update_or_create(
                question=q,
                defaults={'answer': a, 'audience': FAQ.AUDIENCE_TENANT, 'order': i, 'is_active': True},
            )

    # ------------------------------------------------------------- properties
    def _properties(self):
        rows = [
            ('Marina Heights', 'apartment', 'San Francisco', 'CA', 48, 2019,
             'Modern 48-unit apartment building near the Embarcadero — fully occupied since onboarding.'),
            ('Cedar Park Residences', 'apartment', 'Austin', 'TX', 36, 2020,
             'Six-story apartment complex serving young professionals near downtown Austin.'),
            ('Highland Mixed-Use', 'mixed', 'Denver', 'CO', 24, 2021,
             'Ground-floor retail with 24 residential units above — actively managed since 2021.'),
            ('Sunset Garden Apartments', 'apartment', 'Phoenix', 'AZ', 60, 2018,
             '60-unit garden-style apartment community with a strong long-term tenant base.'),
            ('Bayview Commercial', 'commercial', 'Seattle', 'WA', 12, 2022,
             'Commercial office building serving small businesses and creative studios.'),
            ('Willow Creek Homes', 'single_family', 'Portland', 'OR', 18, 2020,
             'Portfolio of 18 single-family rental homes across the Portland metro area.'),
        ]
        for i, (name, ptype, city, state, units, year, desc) in enumerate(rows):
            PropertyShowcase.objects.update_or_create(
                name=name,
                defaults={
                    'property_type': ptype, 'city': city, 'state': state,
                    'units_managed': units, 'year_managed_since': year,
                    'short_description': desc, 'description': desc,
                    'is_active': True, 'is_featured': i < 3, 'order': i,
                },
            )

    # ------------------------------------------------------------------ blog
    def _blog(self):
        categories = ['Maintenance Tips', 'Landlord Advice', 'Rental Management', 'Tenant Handling']
        cat_objs = {}
        for name in categories:
            obj, _ = BlogCategory.objects.get_or_create(name=name)
            cat_objs[name] = obj

        posts = [
            ('5 Preventive Maintenance Tasks That Save Landlords Thousands', 'Maintenance Tips',
             "Small, consistent maintenance habits dramatically reduce major repair costs. Here are five we recommend to every owner.", True),
            ('How to Screen Tenants the Right Way', 'Tenant Handling',
             "Screening done well is the single highest-leverage activity in property management. Here's our framework.", False),
            ('Setting Competitive Rent Without Losing Good Tenants', 'Rental Management',
             "Market-rate rent is a moving target. We share the data we use to set it — and when not to push it.", False),
            ('When to DIY vs. Hire a Property Manager', 'Landlord Advice',
             "Some owners can self-manage forever. Others shouldn't have to. Here's how to know which one you are.", False),
            ('Handling Maintenance Emergencies: The 24-Hour Playbook', 'Maintenance Tips',
             "What a great property manager does in the first 24 hours of an emergency — and why it matters.", False),
            ('Tax-Smart Reporting for Rental Property Owners', 'Landlord Advice',
             "Make tax season painless with reporting practices that you (and your accountant) will love.", False),
        ]
        now = timezone.now()
        for i, (title, cat, excerpt, featured) in enumerate(posts):
            BlogPost.objects.update_or_create(
                title=title,
                defaults={
                    'category': cat_objs[cat],
                    'excerpt': excerpt,
                    'content': (excerpt + '\n\n') * 6,
                    'status': BlogPost.STATUS_PUBLISHED,
                    'is_featured': featured,
                    'published_at': now - timezone.timedelta(days=i * 3),
                    'read_time_minutes': 5 + i % 4,
                },
            )

    # --------------------------------------------------------------------- seo
    def _seo(self):
        pages = [
            ('/', 'Duo Property Management — Professional Property Management Solutions',
             'Premium property management services: maintenance, tenant management, rent collection and 24/7 support.'),
            ('/services/', 'Property Management Services — Duo',
             'Full-service property management: maintenance, tenant management, rent collection, inspections, reporting.'),
            ('/properties/', 'Managed Properties — Duo',
             'Properties professionally managed by our team across the United States.'),
            ('/about/', 'About Duo Property Management',
             'Our story, leadership team, mission and values.'),
            ('/contact/', 'Contact Duo Property Management',
             'Get in touch with our team for property management services or tenant support.'),
            ('/consultation/', 'Free Property Management Consultation — Duo',
             'Request a free consultation. Our team will design a tailored property management plan.'),
        ]
        for path, title, desc in pages:
            SEOSettings.objects.update_or_create(
                path=path,
                defaults={'title': title, 'description': desc,
                          'keywords': 'property management services, rental property management, tenant management'},
            )

