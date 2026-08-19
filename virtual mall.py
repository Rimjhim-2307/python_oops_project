class Shop:
    def __init__(self, shop_name, owner):
        self.shop_name = shop_name
        self.owner = owner
        self.__revenue = 0

    def sell(self):
        print(self.shop_name, "is selling products")

    def add_revenue(self, amount):
        self.__revenue += amount

    def get_revenue(self):
        return self.__revenue


class ClothingShop(Shop):
    def __init__(self, shop_name, owner):
        super().__init__(shop_name, owner)

    def sell(self):
        print(self.shop_name, "is selling clothes")


class FoodShop(Shop):
    def __init__(self, shop_name, owner):
        super().__init__(shop_name, owner)

    def sell(self):
        print(self.shop_name, "is selling food")


class ElectronicsShop(Shop):
    def __init__(self, shop_name, owner):
        super().__init__(shop_name, owner)

    def sell(self):
        print(self.shop_name, "is selling electronics")


shops = [
    ClothingShop("Fashion Store", "Rahul"),
    FoodShop("Food Corner", "Aman"),
    ElectronicsShop("Technical Store", "Riya")
]

for shop in shops:
    shop.sell()