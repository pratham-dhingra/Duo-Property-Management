from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_featured_home', 'is_active', 'updated_at')
    list_editable = ('order', 'is_featured_home', 'is_active')
    list_filter = ('is_featured_home', 'is_active')
    search_fields = ('title', 'short_description', 'description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {'fields': ('title', 'slug', 'icon', 'image', 'order',
                           'is_featured_home', 'is_active')}),
        ('Content', {'fields': ('short_description', 'description',
                                'benefits', 'process_steps')}),
        ('Metadata', {'fields': ('created_at', 'updated_at')}),
    )
