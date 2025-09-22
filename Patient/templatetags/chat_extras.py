from django import template
import os

register = template.Library()

def is_image_file(filename):
    """Check if a file is an image based on its extension."""
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'}
    ext = os.path.splitext(filename)[1].lower()
    return ext in image_extensions

@register.filter
def is_image(filename):
    """Template filter to check if a file is an image."""
    return is_image_file(filename)

@register.filter
def cut(value, arg):
    """Remove a specific prefix or substring from a string."""
    return value.replace(arg, '')
