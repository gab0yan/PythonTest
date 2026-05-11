from src.models.product import Product

class Clothing(Product):
    def apply_discount(self):
        self.price *= 0.8
