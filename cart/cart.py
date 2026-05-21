from decimal import Decimal
from products.models import Product

CART_SESSION_KEY = 'cart'

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if not cart:
            cart = self.session[CART_SESSION_KEY] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.effective_price),
            }
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        self.save()

    def remove(self, product):
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        product_ids = list(self.cart.keys())
        products = {str(p.id): p for p in Product.objects.filter(id__in=product_ids)}
        for product_id, raw in self.cart.items():
            if product_id not in products:
                continue  # product deleted from DB; skip to avoid template errors
            price = Decimal(raw['price'])
            yield {
                'product': products[product_id],
                'quantity': raw['quantity'],
                'price': price,
                'total_price': price * raw['quantity'],
            }

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(
            Decimal(item['price']) * item['quantity']
            for item in self.cart.values()
        )

    def clear(self):
        del self.session[CART_SESSION_KEY]
        self.save()
