from django.views.generic import DetailView, ListView

from .models import PropertyShowcase


class PropertyListView(ListView):
    model = PropertyShowcase
    template_name = 'pages/properties.html'
    context_object_name = 'properties'
    paginate_by = 12

    def get_queryset(self):
        return PropertyShowcase.objects.filter(is_active=True)


class PropertyDetailView(DetailView):
    model = PropertyShowcase
    template_name = 'pages/property_detail.html'
    context_object_name = 'property'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return PropertyShowcase.objects.filter(is_active=True)
