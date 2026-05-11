from src.models.electronics import Electronics
from src.models.clothing import Clothing
from src.models.customer import Customer
from src.services.shop import Shop

def main():
    shop = Shop()
    
    laptop = Electronics(1, "Laptop", 1500)
    phone = Electronics(2, "Phone", 1000)
    shirt = Clothing(3, "Shirt", 50)

    shop.add_product(laptop)
    shop.add_product(phone)
    shop.add_product(shirt)

    print("products")

    shop.display_products()

    customer = Customer()

    customer.add_to_cart(laptop)
    customer.add_to_cart(shirt)

    customer.checkout()

    print(shop)
    print(f"there are {len(shop)} products")

if __name__ == "__main__":
    main()
