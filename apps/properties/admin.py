from django.contrib import admin

from .models import PropertyShowcase


@admin.register(PropertyShowcase)
class PropertyShowcaseAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'property_type', 'units_managed',
                    'is_featured', 'is_active', 'order')
    list_editable = ('is_featured', 'is_active', 'order')
    list_filter = ('property_type', 'is_featured', 'is_active', 'state')
    search_fields = ('name', 'city', 'state', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
