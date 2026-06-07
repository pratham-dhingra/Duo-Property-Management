from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from core.models import BlogCategory

from .models import BlogPost


class BlogListView(ListView):
    template_name = 'pages/blog_list.html'
    context_object_name = 'posts'
    paginate_by = 9

    def get_queryset(self):
        qs = BlogPost.objects.filter(status=BlogPost.STATUS_PUBLISHED)
        query = self.request.GET.get('q', '').strip()
        if query:
            qs = qs.filter(title__icontains=query) | qs.filter(excerpt__icontains=query)
        return qs.select_related('category', 'author')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = BlogCategory.objects.all()
        ctx['featured_post'] = BlogPost.objects.filter(
            status=BlogPost.STATUS_PUBLISHED, is_featured=True
        ).first()
        ctx['search_query'] = self.request.GET.get('q', '')
        return ctx


class BlogCategoryView(BlogListView):
    def get_queryset(self):
        self.category = get_object_or_404(BlogCategory, slug=self.kwargs['slug'])
        return BlogPost.objects.filter(
            status=BlogPost.STATUS_PUBLISHED, category=self.category
        ).select_related('category', 'author')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['active_category'] = self.category
        return ctx


class BlogDetailView(DetailView):
    template_name = 'pages/blog_detail.html'
    context_object_name = 'post'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return BlogPost.objects.filter(
            status=BlogPost.STATUS_PUBLISHED
        ).select_related('category', 'author')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['related_posts'] = BlogPost.objects.filter(
            status=BlogPost.STATUS_PUBLISHED, category=self.object.category
        ).exclude(pk=self.object.pk)[:3]
        return ctx
