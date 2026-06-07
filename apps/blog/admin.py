from django.contrib import admin

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'status',
                    'is_featured', 'published_at', 'updated_at')
    list_editable = ('status', 'is_featured')
    list_filter = ('status', 'is_featured', 'category', 'published_at')
    search_fields = ('title', 'excerpt', 'content', 'meta_keywords')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'published_at'
    autocomplete_fields = ('category', 'author')
    fieldsets = (
        (None, {'fields': ('title', 'slug', 'category', 'author',
                           'cover_image', 'is_featured', 'status',
                           'published_at', 'read_time_minutes')}),
        ('Content', {'fields': ('excerpt', 'content')}),
        ('SEO', {'fields': ('meta_title', 'meta_description', 'meta_keywords')}),
        ('Metadata', {'fields': ('created_at', 'updated_at')}),
    )
