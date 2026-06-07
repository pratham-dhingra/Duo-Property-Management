"""Inbound inquiry models: contact, consultation, maintenance."""
from django.db import models


class BaseInquiry(models.Model):
    """Common fields/behaviour for all inquiry types."""

    STATUS_NEW = 'new'
    STATUS_IN_PROGRESS = 'in_progress'
    STATUS_RESOLVED = 'resolved'
    STATUS_CLOSED = 'closed'
    STATUS_CHOICES = [
        (STATUS_NEW, 'New'),
        (STATUS_IN_PROGRESS, 'In Progress'),
        (STATUS_RESOLVED, 'Resolved'),
        (STATUS_CLOSED, 'Closed'),
    ]

    PRIORITY_LOW = 'low'
    PRIORITY_NORMAL = 'normal'
    PRIORITY_HIGH = 'high'
    PRIORITY_URGENT = 'urgent'
    PRIORITY_CHOICES = [
        (PRIORITY_LOW, 'Low'),
        (PRIORITY_NORMAL, 'Normal'),
        (PRIORITY_HIGH, 'High'),
        (PRIORITY_URGENT, 'Urgent'),
    ]

    full_name = models.CharField(max_length=160)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES,
                              default=STATUS_NEW)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES,
                                default=PRIORITY_NORMAL)
    internal_notes = models.TextField(
        blank=True,
        help_text='Private notes for staff. Not visible to the submitter.'
    )

    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ['-submitted_at']


class ContactInquiry(BaseInquiry):
    """Submission from the general contact form."""

    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()

    class Meta(BaseInquiry.Meta):
        verbose_name = 'Contact inquiry'
        verbose_name_plural = 'Contact inquiries'

    def __str__(self):
        return f'{self.full_name} — {self.subject or "Contact"}'


class ConsultationRequest(BaseInquiry):
    """Submission from the consultation request form."""

    PROPERTY_TYPE_SINGLE = 'single_family'
    PROPERTY_TYPE_MULTI = 'multi_family'
    PROPERTY_TYPE_APARTMENT = 'apartment'
    PROPERTY_TYPE_COMMERCIAL = 'commercial'
    PROPERTY_TYPE_MIXED = 'mixed'
    PROPERTY_TYPE_CHOICES = [
        (PROPERTY_TYPE_SINGLE, 'Single Family'),
        (PROPERTY_TYPE_MULTI, 'Multi-Family'),
        (PROPERTY_TYPE_APARTMENT, 'Apartment Building'),
        (PROPERTY_TYPE_COMMERCIAL, 'Commercial'),
        (PROPERTY_TYPE_MIXED, 'Mixed-Use'),
    ]

    property_type = models.CharField(max_length=30, choices=PROPERTY_TYPE_CHOICES)
    property_size = models.CharField(
        max_length=80,
        help_text="e.g. '12 units', '3 buildings', '4,500 sqft'."
    )
    city = models.CharField(max_length=80)
    state = models.CharField(max_length=80)
    service_needed = models.CharField(
        max_length=160,
        help_text="e.g. 'Full management', 'Tenant placement', 'Maintenance only'."
    )
    message = models.TextField(blank=True)

    class Meta(BaseInquiry.Meta):
        verbose_name = 'Consultation request'
        verbose_name_plural = 'Consultation requests'

    def __str__(self):
        return f'{self.full_name} — {self.get_property_type_display()} ({self.city}, {self.state})'


class MaintenanceRequest(BaseInquiry):
    """Submission from the tenant maintenance request form."""

    SERVICE_PROPERTY_MAINTENANCE = 'property_maintenance'
    SERVICE_TENANT_MANAGEMENT = 'tenant_management'
    SERVICE_RENT_COLLECTION = 'rent_collection'
    SERVICE_LEASE_MANAGEMENT = 'lease_management'
    SERVICE_INSPECTIONS = 'property_inspections'
    SERVICE_FINANCIAL = 'financial_reporting'
    SERVICE_EMERGENCY = 'emergency_support'
    SERVICE_VENDOR = 'vendor_coordination'
    SERVICE_CHOICES = [
        (SERVICE_PROPERTY_MAINTENANCE, 'Property Maintenance'),
        (SERVICE_TENANT_MANAGEMENT, 'Tenant Management'),
        (SERVICE_RENT_COLLECTION, 'Rent Collection'),
        (SERVICE_LEASE_MANAGEMENT, 'Lease Management'),
        (SERVICE_INSPECTIONS, 'Property Inspections'),
        (SERVICE_FINANCIAL, 'Financial Reporting'),
        (SERVICE_EMERGENCY, 'Emergency Support'),
        (SERVICE_VENDOR, 'Vendor Coordination'),
    ]

    # High-level service the submitter is requesting (used when requests originate
    # from the Services pages). Stored as a short choice value for reporting.
    service_required = models.CharField(
        max_length=60, choices=SERVICE_CHOICES,
        default=SERVICE_PROPERTY_MAINTENANCE,
        help_text='High-level service requested (e.g. Property Maintenance)'
    )

    CATEGORY_PLUMBING = 'plumbing'
    CATEGORY_ELECTRICAL = 'electrical'
    CATEGORY_HVAC = 'hvac'
    CATEGORY_APPLIANCE = 'appliance'
    CATEGORY_STRUCTURAL = 'structural'
    CATEGORY_PEST = 'pest'
    CATEGORY_OTHER = 'other'
    CATEGORY_CHOICES = [
        (CATEGORY_PLUMBING, 'Plumbing'),
        (CATEGORY_ELECTRICAL, 'Electrical'),
        (CATEGORY_HVAC, 'Heating / Cooling'),
        (CATEGORY_APPLIANCE, 'Appliance'),
        (CATEGORY_STRUCTURAL, 'Structural'),
        (CATEGORY_PEST, 'Pest Control'),
        (CATEGORY_OTHER, 'Other'),
    ]

    property_address = models.CharField(max_length=240)
    unit_number = models.CharField(max_length=40, blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES,
                                default=CATEGORY_OTHER)
    is_emergency = models.BooleanField(default=False)
    description = models.TextField()
    preferred_access_time = models.CharField(
        max_length=160, blank=True,
        help_text='When can our team enter the unit? e.g. "Weekdays after 4 PM".'
    )

    class Meta(BaseInquiry.Meta):
        verbose_name = 'Maintenance request'
        verbose_name_plural = 'Maintenance requests'

    def save(self, *args, **kwargs):
        if self.is_emergency and self.priority == self.PRIORITY_NORMAL:
            self.priority = self.PRIORITY_URGENT
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.full_name} — {self.get_category_display()} @ {self.property_address}'

