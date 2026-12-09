from products.models import Product


class Cart:
    """Корзина хранится в сессии: {'id товара': количество}."""

    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.setdefault('cart', {})

    def add(self, product, quantity=1):
        if product.count <= 0:
            return  # товара нет в наличии
        key = str(product.id)
        new_quantity = min(self.cart.get(key, 0) + quantity, product.count)
        self.cart[key] = max(new_quantity, 1)
        self.save()

    def update(self, product, quantity):
        key = str(product.id)
        if quantity <= 0:
            self.remove(product)
            return
        self.cart[key] = min(quantity, max(product.count, 1))
        self.save()

    def remove(self, product):
        self.cart.pop(str(product.id), None)
        self.save()

    def clear(self):
        self.session['cart'] = {}
        self.session.modified = True

    def save(self):
        self.session.modified = True

    def items(self):
        products = Product.objects.filter(id__in=self.cart.keys())
        for product in products:
            quantity = self.cart[str(product.id)]
            yield {
                'product': product,
                'quantity': quantity,
                'subtotal': product.price * quantity,
            }

    def __len__(self):
        return sum(self.cart.values())


class Favorites:
    """Избранное хранится в сессии: список id товаров."""

    def __init__(self, request):
        self.session = request.session
        self.ids = self.session.setdefault('favorites', [])

    def toggle(self, product):
        if product.id in self.ids:
            self.ids.remove(product.id)
        else:
            self.ids.append(product.id)
        self.session.modified = True

    def products(self):
        return Product.objects.filter(id__in=self.ids)

    def __len__(self):
        return len(self.ids)
