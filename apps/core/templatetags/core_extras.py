"""Small reusable template helpers."""
from django import template

register = template.Library()


@register.filter
def times(value):
    """Return a range iterator. Usage: ``{% for i in 5|times %}…{% endfor %}``."""
    try:
        return range(int(value))
    except (TypeError, ValueError):
        return range(0)


@register.filter
def split(value, delimiter=','):
    """Split a string by delimiter. Usage: ``{{ "a,b,c"|split:"," }}``."""
    if value is None:
        return []
    return [s.strip() for s in str(value).split(delimiter) if s.strip()]


@register.filter
def get_item(dictionary, key):
    """Allow `{{ mydict|get_item:key }}` lookups in templates."""
    if dictionary is None:
        return ''
    try:
        return dictionary.get(key, '')
    except AttributeError:
        return ''
