# your_app/templatetags/custom_tags.py
from django import template

register = template.Library()

# Define a custom tag
@register.filter
def multiply(value, arg):
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return ''