from django.conf import settings
from store_app.models import Product


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1):
        """Add a product to the cart or update quantity if it already exists."""
        product_id = str(product.id)
        image_url = ''
        try:
            image_url = product.image.url
        except Exception:
            image_url = str(product.image) if product.image else ''

        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price),
                'name': product.name,
                'image': image_url,
            }
        
        self.cart[product_id]['quantity'] += quantity
        self.save()

    def save(self):
        """Mark the session as modified to ensure it's saved."""
        self.session.modified = True

    def remove(self, product):
        """Remove a product from the cart."""
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def decrement(self, product):
        """Decrease quantity of a product in the cart."""
        product_id = str(product.id)
        if product_id in self.cart:
            if self.cart[product_id]['quantity'] > 1:
                self.cart[product_id]['quantity'] -= 1
            else:
                self.remove(product)
            self.save()

    def clear(self):
        """Clear the entire cart."""
        self.session[settings.CART_SESSION_ID] = {}
        self.save()

    def get_cart_items(self):
        """Get all items in the cart with product details."""
        cart_items = []
        for product_id, item_data in self.cart.items():
            try:
                product = Product.objects.get(id=int(product_id))
                cart_items.append({
                    'product': product,
                    'product_id': int(product_id),
                    'quantity': item_data['quantity'],
                    'price': float(item_data['price']),
                    'name': item_data.get('name', product.name),
                    'image': item_data.get('image', str(product.image)),
                    'total': float(item_data['price']) * item_data['quantity']
                })
            except Product.DoesNotExist:
                pass
        return cart_items

    def get_total_amount(self):
        """Calculate total amount in the cart."""
        total = 0
        for item in self.get_cart_items():
            total += item['total']
        return total

    def get_total_quantity(self):
        """Get total quantity of items in the cart."""
        total_qty = 0
        for product_id, item_data in self.cart.items():
            total_qty += item_data['quantity']
        return total_qty

    def __len__(self):
        """Return the total number of items in the cart."""
        return sum(item['quantity'] for item in self.cart.values())

    def __iter__(self):
        """Iterate over cart items."""
        return iter(self.get_cart_items())
