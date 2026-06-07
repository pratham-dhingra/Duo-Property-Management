"""Service catalogue models."""
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Service(models.Model):
    """A service offered by the property management company."""

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    short_description = models.CharField(
        max_length=240,
        help_text='Shown on cards (home page + services overview).'
    )
    description = models.TextField(
        help_text='Full description shown on the services detail section.'
    )
    icon = models.CharField(
        max_length=40, blank=True,
        help_text="Icon key, e.g. 'wrench', 'users', 'cash', 'clipboard', "
                  "'file-text', 'chart-bar', 'shield', 'truck'."
    )
    image = models.ImageField(upload_to='services/', blank=True, null=True)

    benefits = models.TextField(
        blank=True,
        help_text='One benefit per line — rendered as a bullet list.'
    )
    process_steps = models.TextField(
        blank=True,
        help_text='One step per line — rendered as a numbered list.'
    )

    # Display
    order = models.PositiveIntegerField(default=0)
    is_featured_home = models.BooleanField(
        default=True,
        help_text='Show this service on the home page services overview.'
    )
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('services:detail', kwargs={'slug': self.slug})

    @property
    def benefit_list(self):
        return [b.strip() for b in self.benefits.splitlines() if b.strip()]

    @property
    def process_list(self):
        return [s.strip() for s in self.process_steps.splitlines() if s.strip()]

