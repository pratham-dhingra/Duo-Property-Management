from django.contrib import admin

from .models import (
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


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Singleton — no add/delete buttons, just edit the single row."""

    save_on_top = True
    fieldsets = (
        ('Brand', {'fields': ('company_name', 'tagline', 'short_description', 'logo')}),
        ('Contact', {
            'fields': ('email', 'phone', 'emergency_phone', 'business_hours'),
        }),
        ('Office address', {
            'fields': (
                'address_line1', 'address_line2', 'city', 'state',
                'postal_code', 'country', 'google_maps_embed',
            ),
        }),
        ('Social', {'fields': ('facebook_url', 'linkedin_url',
                               'twitter_url', 'instagram_url')}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SEOSettings)
class SEOSettingsAdmin(admin.ModelAdmin):
    list_display = ('path', 'title', 'canonical_url')
    search_fields = ('path', 'title', 'description', 'keywords')
    list_filter = ('path',)
    ordering = ('path',)
    save_on_top = True


@admin.register(HeroStat)
class HeroStatAdmin(admin.ModelAdmin):
    list_display = ('value', 'label', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('label', 'value')
    ordering = ('order',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role', 'rating', 'is_featured', 'order')
    list_editable = ('is_featured', 'order')
    list_filter = ('is_featured', 'rating')
    search_fields = ('full_name', 'role', 'quote')
    ordering = ('order', 'full_name')


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('full_name', 'role', 'bio')
    ordering = ('order', 'full_name')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'audience', 'order', 'is_active')
    list_editable = ('audience', 'order', 'is_active')
    list_filter = ('audience', 'is_active')
    search_fields = ('question', 'answer')
    ordering = ('audience', 'order')


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ('order', 'title')
    list_editable = ('title',)
    ordering = ('order',)


@admin.register(WhyChooseUsPoint)
class WhyChooseUsPointAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'description')
    ordering = ('order',)


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    ordering = ('name',)
