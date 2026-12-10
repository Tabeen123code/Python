class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def buy(self, quantity):
        if quantity < self.stock:
            self.stock -= quantity
            print("Purchase Successful.")
        else:
            print("Not enough stock.")

    def restock(self, quantity):
        self.stock += quantity

    def apply_discount(self, percent):
        self.price -= self.price * percent / 100

    def show_product(self):
        print("Name: ", self.name)
        print("Price: ", self.price)
        print("Stock: ", self.stock)

product = Product("CPU", 1000, 10)

product.buy(5)
product.restock(3)
product.buy(3)
product.apply_discount(10)

product.show_product()