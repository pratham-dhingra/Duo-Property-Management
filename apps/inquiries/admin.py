from django.contrib import admin

from .models import ConsultationRequest, ContactInquiry, MaintenanceRequest


class BaseInquiryAdmin(admin.ModelAdmin):
    """Shared admin behaviour for the three inquiry models."""

    readonly_fields = ('submitted_at', 'updated_at')
    list_filter = ('status', 'priority', 'submitted_at')
    date_hierarchy = 'submitted_at'
    save_on_top = True
    list_per_page = 50
    ordering = ('-submitted_at',)
    actions = ('mark_in_progress', 'mark_resolved', 'mark_closed')

    @admin.action(description='Mark selected as In Progress')
    def mark_in_progress(self, request, queryset):
        queryset.update(status=ContactInquiry.STATUS_IN_PROGRESS)

    @admin.action(description='Mark selected as Resolved')
    def mark_resolved(self, request, queryset):
        queryset.update(status=ContactInquiry.STATUS_RESOLVED)

    @admin.action(description='Mark selected as Closed')
    def mark_closed(self, request, queryset):
        queryset.update(status=ContactInquiry.STATUS_CLOSED)


@admin.register(ContactInquiry)
class ContactInquiryAdmin(BaseInquiryAdmin):
    list_display = ('full_name', 'email', 'subject', 'status',
                    'priority', 'submitted_at')
    list_editable = ('status', 'priority')
    search_fields = ('full_name', 'email', 'subject', 'message')


@admin.register(ConsultationRequest)
class ConsultationRequestAdmin(BaseInquiryAdmin):
    list_display = ('full_name', 'email', 'property_type', 'city', 'state',
                    'status', 'priority', 'submitted_at')
    list_editable = ('status', 'priority')
    list_filter = ('property_type', 'state') + BaseInquiryAdmin.list_filter
    search_fields = ('full_name', 'email', 'city', 'state',
                     'service_needed', 'message')


@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(BaseInquiryAdmin):
    list_display = ('full_name', 'service_required', 'category', 'property_address',
                    'is_emergency', 'status', 'priority', 'submitted_at')
    list_editable = ('status', 'priority')
    list_filter = ('service_required', 'category', 'is_emergency') + BaseInquiryAdmin.list_filter
    search_fields = ('full_name', 'email', 'property_address',
                     'unit_number', 'description', 'service_required')
