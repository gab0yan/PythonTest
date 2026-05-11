from src.models.product import Product

class Electronics(Product):
    def apply_discount(self):
        self.price *= 0.9
