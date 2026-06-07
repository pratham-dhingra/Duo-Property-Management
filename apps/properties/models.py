"""Managed-properties showcase models. NOT a marketplace."""
from django.db import models
from django.utils.text import slugify


class PropertyShowcase(models.Model):
    """A property managed by the company — shown in a showcase grid.

    No pricing, no availability, no buy/sell — this is portfolio content.
    """

    TYPE_RESIDENTIAL = 'residential'
    TYPE_APARTMENT = 'apartment'
    TYPE_COMMERCIAL = 'commercial'
    TYPE_MIXED = 'mixed'
    TYPE_SINGLE_FAMILY = 'single_family'
    TYPE_CHOICES = [
        (TYPE_RESIDENTIAL, 'Residential Complex'),
        (TYPE_APARTMENT, 'Apartment Building'),
        (TYPE_COMMERCIAL, 'Commercial Building'),
        (TYPE_MIXED, 'Mixed-Use Property'),
        (TYPE_SINGLE_FAMILY, 'Single Family Portfolio'),
    ]

    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    property_type = models.CharField(max_length=30, choices=TYPE_CHOICES,
                                     default=TYPE_APARTMENT)

    city = models.CharField(max_length=80)
    state = models.CharField(max_length=80)
    units_managed = models.PositiveIntegerField(default=1,
                                                help_text='Number of rentable units.')
    year_managed_since = models.PositiveIntegerField(blank=True, null=True)

    short_description = models.CharField(max_length=240)
    description = models.TextField(blank=True)

    image = models.ImageField(upload_to='properties/', blank=True, null=True)
    image_alt = models.CharField(
        max_length=180, blank=True,
        help_text='Alt text for SEO/accessibility (e.g. "Modern apartment building in Austin, TX").'
    )

    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Managed property'
        verbose_name_plural = 'Managed properties'
        ordering = ['order', '-is_featured', 'name']

    def __str__(self):
        return f'{self.name} — {self.city}, {self.state}'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f'{self.name}-{self.city}')[:180]
        super().save(*args, **kwargs)

    @property
    def location(self):
        return f'{self.city}, {self.state}'

