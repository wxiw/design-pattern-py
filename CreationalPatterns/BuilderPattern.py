# 产品（Product）：要构建的复杂对象。产品类通常包含多个部分或属性。

# 抽象建造者（Builder）：定义了构建产品的抽象接口，包括构建产品的各个部分的方法。

# 具体建造者（Concrete Builder）：实现抽象建造者接口，具体确定如何构建产品的各个部分，并负责返回最终构建的产品。

# 指导者（Director）：负责调用建造者的方法来构建产品，指导者并不了解具体的构建过程，只关心产品的构建顺序和方式。
from abc import ABC, abstractmethod


# 产品类，表示要构建的复杂对象
# 抽象基类 Item，定义了所有物品的基本接口
class Item(ABC):
    @abstractmethod
    def name(self):
        """抽象方法：获取物品名称"""
        ...

    @abstractmethod
    def packing(self):
        """抽象方法：获取物品包装方式"""
        ...

    @abstractmethod
    def price(self):
        """抽象方法：获取物品价格"""
        ...


class Packing(ABC):
    @abstractmethod
    def pack(self): ...


class Wrapper(Packing):
    def pack(self):
        return "Wrapper"


class Bottle(Packing):
    def pack(self):
        return "Bottle"


class Burger(Item):  # 定义一个Burger类，继承自Item类
    def packing(self):  # 定义packing方法，用于返回包装方式
        return Wrapper()  # 返回一个Wrapper包装对象

    @abstractmethod
    def price(self):  # 定义price方法，用于返回价格
        ...

    def name(self):  # 定义name方法，用于返回名称
        ...


class ColdDrink(Item):  # 定义一个ColdDrink类，继承自Item类
    def packing(self):  # 定义packing方法，用于返回包装方式
        return Bottle()  # 返回一个Bottle包装对象

    @abstractmethod
    def price(self):  # 定义price方法，用于返回价格
        ...

    def name(self):  # 定义name方法，用于返回名称
        ...


class VegBurger(Burger):  # 定义一个VegBurger类，继承自Burger类
    def price(self):  # 定义price方法，用于返回价格
        return 25.0  # 返回价格25.0

    def name(self):  # 定义name方法，用于返回名称
        return "Veg Burger"  # 返回名称"Veg Burger"


class ChickenBurger(Burger):  # 定义一个ChickenBurger类，继承自Burger类
    def price(self):  # 定义price方法，用于返回价格
        return 50.5  # 返回价格50.5

    def name(self):  # 定义name方法，用于返回名称
        return "Chicken Burger"  # 返回名称"Chicken Burger"


class Coke(ColdDrink):  # 定义一个Coke类，继承自ColdDrink类
    def price(self):  # 定义price方法，用于返回价格
        return 30.0  # 返回价格30.0

    def name(self):  # 定义name方法，用于返回名称
        return "Coke"  # 返回名称"Coke"


class Pepsi(ColdDrink):  # 定义一个Pepsi类，继承自ColdDrink类
    def price(self):  # 定义price方法，用于返回价格
        return 35.0  # 返回价格35.0

    def name(self):  # 定义name方法，用于返回名称
        return "Pepsi"  # 返回名称"Pepsi"


class Meal:
    def __init__(self):  # 初始化方法，用于创建类的实例时初始化对象的属性
        self.items = []  # 初始化一个空列表，用于存储队列中的元素

    def addItem(self, item):
        """向餐点中添加项目的方法"""
        self.items.append(item)  # 将项目添加到items列表中

    def getCost(self):
        """计算餐点总价格的方法"""
        cost = 0  # 初始化总价格为0
        for item in self.items:  # 遍历items列表中的所有项目
            cost += item.price()  # 将每个项目的价格累加到总价格中
        return cost  # 返回计算得到的总价格

    def showItems(self):
        """显示餐点中所有项目的方法"""
        for item in self.items:  # 遍历items列表中的所有项目
            print(
                f"Item : {item.name()}, Packing : {item.packing().pack()}, Price : {item.price()}"
            )


class MealBuilder:
    def prepareVegMeal(self):
        meal = Meal()
        meal.addItem(VegBurger())
        meal.addItem(Coke())
        return meal

    def prepareNonVegMeal(self):
        meal = Meal()
        meal.addItem(ChickenBurger())
        meal.addItem(Pepsi())
        return meal


if __name__ == "__main__":
    mealBuilder = MealBuilder()

    vegMeal = mealBuilder.prepareVegMeal()
    print("Veg Meal")
    vegMeal.showItems()
    print(f"Total Cost: {vegMeal.getCost()}")

    nonVegMeal = mealBuilder.prepareNonVegMeal()
    print("\nNon-Veg Meal")
    nonVegMeal.showItems()
    print(f"Total Cost: {nonVegMeal.getCost()}")
# 运行结果
# Veg Meal
# Item : Veg Burger, Packing : Wrapper, Price : 25.0
# Item : Coke, Packing : Bottle, Price : 30.0
# Total Cost: 55.0
# Non-Veg Meal
# Item : Chicken Burger, Packing : Wrapper, Price : 50.5
# Item : Pepsi, Packing : Bottle, Price : 35.0
# Total Cost: 85.5
