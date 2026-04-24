class OnlineShop:
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        total = self.price * self.quantity
        return f"Jami: {total} so'm"

    def apply_discount(self, percent):
        total = self.price * self.quantity
        discount_price = total * (1 - percent / 100)
        return f"Chegirmadan keyin: {int(discount_price)} so'm"


shop = OnlineShop("Telefon", 10000, 3)

print(shop.total_price())         
print(shop.apply_discount(10))
