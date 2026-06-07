"""Make global site settings + SEO metadata available to all templates."""
from django.db.utils import OperationalError, ProgrammingError

from .models import SEOSettings, SiteSettings


def site_settings(request):
    """Inject `site` and `seo` into every template context."""
    try:
        site = SiteSettings.load()
    except (OperationalError, ProgrammingError):
        # Database not migrated yet — return safe empty defaults.
        site = None

    seo = None
    try:
        seo = SEOSettings.objects.filter(path=request.path).first()
    except (OperationalError, ProgrammingError):
        pass

    return {
        'site': site,
        'seo': seo,
    }
