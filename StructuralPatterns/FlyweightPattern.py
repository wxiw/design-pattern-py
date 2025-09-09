# 享元模式（Flyweight Pattern）主要用于减少创建对象的数量，以减少内存占用和提高性能。
# 这种类型的设计模式属于结构型模式，它提供了减少对象数量从而改善应用所需的对象结构的方式。
# 通过 “分离对象的共性（内部状态）与个性（外部状态）”，复用多个相似对象的共性部分，减少系统中对象的总数量，从而节省内存资源。

# 享元模式尝试重用现有的同类对象，如果未找到匹配的对象，则创建新对象。我们将通过创建 5 个对象来画出 20 个分布于不同位置的圆来演示这种模式。
# 意图
#   通过共享对象来减少创建大量相似对象时的内存消耗。。

# 主要解决的问题
#   避免因创建大量对象而导致的内存溢出问题。
#   通过共享对象，提高内存使用效率。
# 使用场景
#   当系统中存在大量相似或相同的对象。
#   对象的创建和销毁成本较高。
#   对象的状态可以外部化，即对象的部分状态可以独立于对象本身存在。
# 实现方式
#   定义享元接口：创建一个享元接口，规定可以共享的状态。
#   创建具体享元类：实现该接口的具体类，包含内部状态。
#   使用享元工厂：创建一个工厂类，用于管理享元对象的创建和复用。
# 关键代码
#   HashMap：使用哈希表存储已经创建的享元对象，以便快速检索。
# 应用实例
#   Java中的String对象：字符串常量池中已经存在的字符串会被复用。
#   数据库连接池：数据库连接被复用，避免频繁创建和销毁连接。
# 优点
#   减少内存消耗：通过共享对象，减少了内存中对象的数量。
#   提高效率：减少了对象创建的时间，提高了系统效率。
# 缺点
#   增加系统复杂度：需要分离内部状态和外部状态，增加了设计和实现的复杂性。
#   线程安全问题：如果外部状态处理不当，可能会引起线程安全问题。
# 使用建议
#   在创建大量相似对象时考虑使用享元模式。
#   确保享元对象的内部状态是共享的，而外部状态是独立于对象的。
# 注意事项
#   状态分离：明确区分内部状态和外部状态，避免混淆。
#   享元工厂：使用享元工厂来控制对象的创建和复用，确保对象的一致性和完整性。

# 结构
#   享元模式包含以下几个核心角色：

#   享元工厂（Flyweight Factory）:
#   负责创建和管理享元对象，通常包含一个池（缓存）用于存储和复用已经创建的享元对象。

#   具体享元（Concrete Flyweight）:
#   实现了抽象享元接口，包含了内部状态和外部状态。内部状态是可以被共享的，而外部状态则由客户端传递。

#   抽象享元（Flyweight）:
#   定义了具体享元和非共享享元的接口，通常包含了设置外部状态的方法。

#   客户端（Client）:
#   使用享元工厂获取享元对象，并通过设置外部状态来操作享元对象。客户端通常不需要关心享元对象的具体实现。
from abc import ABC, abstractmethod


class Flyweight(ABC):
    """
    抽象享元：享元接口，定义了对象的接口
    """

    @abstractmethod
    def operation(self, extrinsic_state): ...


class ConcreteFlyweight(Flyweight):
    """
    具体享元类：实现了享元接口
    """

    def __init__(self, intrinsic_state):
        self._intrinsic_state = intrinsic_state

    def operation(self, extrinsic_state):
        print(f"具体享元: 内部状态 {self._intrinsic_state}, 外部状态 {extrinsic_state}")


class FlyweightFactory:
    """
    享元工厂类：负责创建和管理享元对象
    """

    def __init__(self):
        self._flyweights = {}

    def get_flyweight(self, key):
        """
        获取享元对象，如果不存在则创建
        """
        if key not in self._flyweights:
            self._flyweights[key] = ConcreteFlyweight(key)
            print(f"创建新的享元对象: {key}")
        else:
            print(f"使用已存在的享元对象: {key}")
        return self._flyweights[key]

    def list_flyweights(self):
        """
        列出所有享元对象
        """
        count = len(self._flyweights)
        print(f"\n总共有 {count} 个享元对象:")
        for key in self._flyweights:
            print(key)


# 客户端代码
# if __name__ == "__main__":
#     factory = FlyweightFactory()

#     # 获取享元对象并执行操作
#     flyweight1 = factory.get_flyweight("A")
#     flyweight1.operation("外部状态1")

#     flyweight2 = factory.get_flyweight("B")
#     flyweight2.operation("外部状态2")

#     # 获取已存在的享元对象
#     flyweight3 = factory.get_flyweight("A")
#     flyweight3.operation("外部状态3")

#     # 列出所有享元对象
#     factory.list_flyweights()


class FontFlyweight:
    """具体享元类：字体对象"""

    def __init__(self, font_family, font_size, font_weight):
        self.font_family = font_family  # 内部状态
        self.font_size = font_size  # 内部状态
        self.font_weight = font_weight  # 内部状态

    def render(self, text, color, position):
        """渲染文本，color 和 position 是外部状态"""
        print(
            f"Rendering '{text}' with font [{self.font_family}, {self.font_size}, {self.font_weight}] "
            f"at {position} in color {color}"
        )


class FontFlyweightFactory:
    """享元工厂类：管理字体对象的创建和复用"""

    def __init__(self):
        self._flyweights = {}

    def get_flyweight(self, font_family, font_size, font_weight):
        key = (font_family, font_size, font_weight)
        if key not in self._flyweights:
            self._flyweights[key] = FontFlyweight(font_family, font_size, font_weight)
            print(f"Creating new FontFlyweight: {key}")
        else:
            print(f"Reusing existing FontFlyweight: {key}")
        return self._flyweights[key]

    def list_flyweights(self):
        count = len(self._flyweights)
        print(f"\nTotal FontFlyweights: {count}")
        for key in self._flyweights:
            print(key)


def text_editor_demo():
    """客户端代码：模拟文本编辑器中的字体渲染"""
    factory = FontFlyweightFactory()

    # 模拟渲染文本
    texts = [
        ("Hello, World!", "Arial", 12, "Normal", "Black", (10, 10)),
        ("Design Patterns", "Arial", 12, "Normal", "Blue", (10, 30)),
        ("Flyweight Pattern", "Times New Roman", 14, "Bold", "Red", (10, 50)),
        ("Hello, World!", "Arial", 12, "Normal", "Green", (10, 70)),
        ("Flyweight Pattern", "Times New Roman", 14, "Bold", "Black", (10, 90)),
    ]

    for text, font_family, font_size, font_weight, color, position in texts:
        flyweight = factory.get_flyweight(font_family, font_size, font_weight)
        flyweight.render(text, color, position)

    factory.list_flyweights()


if __name__ == "__main__":
    text_editor_demo()
