from django import template

register = template.Library()

@register.filter
def dict_get(d, key):
    return d.get(key, '')

@register.filter
def divisibleby(value, arg):
    try:
        return int(value) % int(arg) == 0
    except (ValueError, ZeroDivisionError):
        return False
