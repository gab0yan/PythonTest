class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.name} added to shop")

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
            print(f"{product.name} removed from shop")
        else:
            print(f"{product.name} not in shop")

    def search_product(self, key):
        for product in self.products:
            if str(product.name) == str(key.lower()) or str(product.id) == str(key.lower()):
                return product

        return None

    def display_products(self):
        if not self.products:
            print("no products")
            return

        for product in self.products:
            product.display_info()


    def __len__(self):
        return len(self.products)

    def __str__(self):
        return f"this shop has {len(self.products)} products"


