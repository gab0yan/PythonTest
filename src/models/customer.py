class Customer:
    def __init__(self):
        self.cart = []

    def add_to_cart(self, product):
        self.cart.append(product)
        print(f"added {product.name}")

    def remove_from_cart(self, product):
        if product in self.cart:
            self.cart.remove(product)
            print(f"removed {product.name}")
        else:
            print(f"not in cart")

    def checkout(self):
        total = 0
        print("checkout")

        for product in self.cart:
            product.apply_discount()
            product.display_info()

            total += product.price

        print(f"your total is {total}")
