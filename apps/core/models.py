"""Core site-wide models: settings, SEO, team, testimonials, FAQs, stats."""
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.text import slugify


class TimestampedModel(models.Model):
    """Abstract base providing created/updated timestamps."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteSettings(models.Model):
    """Singleton-style model for global site configuration shown in templates."""

    company_name = models.CharField(max_length=120, default='Duo Property Management')
    tagline = models.CharField(max_length=200, blank=True,
                               default='Professional Property Management Solutions')
    short_description = models.TextField(
        blank=True,
        default='We help property owners manage tenants, maintenance, operations '
                'and rental workflows efficiently.',
    )
    logo = models.ImageField(upload_to='site/', blank=True, null=True)

    # Contact
    email = models.EmailField(default='duopropertymanagementtx@gmail.com')
    phone = models.CharField(max_length=40, default='+1 (972) 878-4926')
    emergency_phone = models.CharField(max_length=40, default='+1 (972) 878-4926')
    address_line1 = models.CharField(max_length=200, default='1200 Market Street')
    address_line2 = models.CharField(max_length=200, blank=True, default='Suite 400')
    city = models.CharField(max_length=80, default='San Francisco')
    state = models.CharField(max_length=80, default='CA')
    postal_code = models.CharField(max_length=20, default='94103')
    country = models.CharField(max_length=80, default='United States')
    business_hours = models.CharField(max_length=200,
                                      default='Mon – Fri · 8:00 AM – 6:00 PM')

    # Social
    facebook_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)

    # Map
    google_maps_embed = models.TextField(
        blank=True,
        help_text='Paste the Google Maps embed iframe HTML here.'
    )

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.company_name

    def save(self, *args, **kwargs):  # enforce singleton
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class SEOSettings(models.Model):
    """Per-page SEO metadata, keyed by a URL path (e.g. '/', '/services/')."""

    path = models.CharField(max_length=200, unique=True,
                            help_text="URL path this metadata applies to, e.g. '/' or '/about/'.")
    title = models.CharField(max_length=180)
    description = models.CharField(max_length=300)
    keywords = models.CharField(max_length=300, blank=True)
    canonical_url = models.URLField(blank=True)
    og_image = models.ImageField(upload_to='seo/', blank=True, null=True)

    class Meta:
        verbose_name = 'SEO Setting'
        verbose_name_plural = 'SEO Settings'
        ordering = ['path']

    def __str__(self):
        return f'{self.path} — {self.title[:40]}'


class HeroStat(models.Model):
    """A single stat card shown in the trust stats section on the home page."""

    label = models.CharField(max_length=80)
    value = models.CharField(max_length=40, help_text="e.g. '500+', '98%'")
    icon = models.CharField(max_length=40, blank=True,
                            help_text='Optional icon key (building, users, wrench, chart).')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.value} {self.label}'


class Testimonial(TimestampedModel):
    """Client / property owner testimonial."""

    full_name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True,
                            help_text="e.g. 'Property Owner — 12 units'")
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    quote = models.TextField()
    rating = models.PositiveSmallIntegerField(
        default=5, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return f'{self.full_name} ({self.rating}★)'


class TeamMember(TimestampedModel):
    """Leadership and operations team member shown on About page."""

    full_name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    linkedin_url = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.full_name} — {self.role}'


class FAQ(TimestampedModel):
    """Frequently asked question, scoped by audience."""

    AUDIENCE_OWNER = 'owner'
    AUDIENCE_TENANT = 'tenant'
    AUDIENCE_GENERAL = 'general'
    AUDIENCE_CHOICES = [
        (AUDIENCE_OWNER, 'Property Owners'),
        (AUDIENCE_TENANT, 'Tenants'),
        (AUDIENCE_GENERAL, 'General'),
    ]

    question = models.CharField(max_length=250)
    answer = models.TextField()
    audience = models.CharField(max_length=20, choices=AUDIENCE_CHOICES,
                                default=AUDIENCE_GENERAL)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
        ordering = ['audience', 'order', 'id']

    def __str__(self):
        return self.question


class ProcessStep(models.Model):
    """A step in the home-page 'Our Management Process' timeline."""

    title = models.CharField(max_length=120)
    description = models.TextField()
    icon = models.CharField(max_length=40, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.order}. {self.title}'


class WhyChooseUsPoint(models.Model):
    """Bullet point shown in the 'Why Choose Us' section on the home page."""

    title = models.CharField(max_length=120)
    description = models.TextField()
    icon = models.CharField(max_length=40, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class BlogCategory(models.Model):
    """Shared lookup for blog categories (kept in core to avoid circular deps)."""

    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=80, unique=True, blank=True)

    class Meta:
        verbose_name_plural = 'Blog categories'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

