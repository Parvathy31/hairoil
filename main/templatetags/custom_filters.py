from django import template

register = template.Library()


@register.filter
def get_negative_range(value):
    """Returns range for remaining stars"""
    return range(5 - value)


@register.filter
def split(value, key):
    """Split the string by the given key"""
    return value.split(key)


@register.filter
def strip(value):
    """Strip whitespace from string"""
    return value.strip()
