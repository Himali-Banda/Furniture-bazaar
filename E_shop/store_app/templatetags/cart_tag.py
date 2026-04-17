from django import template
from django.conf import settings
from cart.cart import Cart

register = template.Library()


@register.filter
def cart_total_items(request):
    """Get total number of items in cart"""
    cart = Cart(request)
    return cart.get_total_quantity()


@register.filter
def cart_total_price(request):
    """Get total price of items in cart"""
    cart = Cart(request)
    return cart.get_total_amount()


@register.filter
def multiply(value, arg):
    """Multiply the value by the argument"""
    try:
        return int(value) * int(arg)
    except (ValueError, TypeError):
        return 0


@register.inclusion_tag('cart_tags/mini_cart.html')
def mini_cart(request):
    """Render mini cart"""
    cart = Cart(request)
    cart_items = cart.get_cart_items()
    total_price = cart.get_total_amount()
    total_quantity = cart.get_total_quantity()
    
    return {
        'cart_items': cart_items,
        'total_price': total_price,
        'total_quantity': total_quantity,
    }
