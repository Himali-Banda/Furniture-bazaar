from .cart import Cart


def cart_total_amount(request):
    """Add cart total amount and total quantity to the template context."""
    cart = Cart(request)
    total_amount = cart.get_total_amount()
    total_quantity = cart.get_total_quantity()
    
    return {
        'cart_total_amount': total_amount,
        'cart_total_quantity': total_quantity,
        'cart': cart,
    }
