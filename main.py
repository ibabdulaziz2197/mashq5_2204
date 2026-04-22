# 7
class FoodOrder:
    def __init__(self, food, price, is_delivered):
        self.food = food
        self.price = price
        self.is_delivered = is_delivered

    def deliver(self):
        self.is_delivered = True
        print("Buyurtma yetkazildi")

    def status(self):
        if self.is_delivered:
            print("Buyurtma yetkazildi")
        else:
            print("Hali yetkazilmadi")



order = FoodOrder("Lavash", 25000, False)

order.status()
order.deliver()
order.status()
