# 组合（Composite）模式，又叫做树形模式，主要用来处理树形结构数据。是将一组对象组织成树形结构，以表示一种“部分-整体”的层次结构。让客户端可以统一单个对象和组合对象的处理逻辑。

# 介绍
# 意图
# 将对象组合成树形结构以表示"部分-整体"的层次结构。组合模式使得用户对单个对象和组合对象的使用具有一致性。

# 主要解决的问题
#   简化树形结构中对象的处理，无论它们是单个对象还是组合对象。
#   解耦客户端代码与复杂元素的内部结构，使得客户端可以统一处理所有类型的节点。
# 使用场景
#   当需要表示对象的层次结构时，如文件系统或组织结构。
#   当希望客户端代码能够以一致的方式处理树形结构中的所有对象时。
# 实现方式
#   统一接口：定义一个接口，所有对象（树枝和叶子）都实现这个接口。
#   组合结构：树枝对象包含一个接口的引用列表，这些引用可以是叶子或树枝。
# 关键代码
#   Component接口：定义了所有对象必须实现的操作。
#   Leaf类：实现Component接口，代表树中的叶子节点。
#   Composite类：也实现Component接口，并包含其他Component对象的集合。
# 应用实例
#   算术表达式：构建一个由操作数、操作符和子表达式组成的树形结构。
#   GUI组件：在Java的AWT和Swing库中，容器（如Panel）可以包含其他组件（如按钮和复选框）。
# 优点
#   简化客户端代码：客户端可以统一处理所有类型的节点。
#   易于扩展：可以轻松添加新的叶子类型或树枝类型。
# 缺点
#   违反依赖倒置原则：组件的声明是基于具体类而不是接口，这可能导致代码的灵活性降低。
# 使用建议
#   在设计时，优先使用接口而非具体类，以提高系统的灵活性和可维护性。
#   适用于需要处理复杂树形结构的场景，如文件系统、组织结构等。
# 注意事项
#   在实现时，确保所有组件都遵循统一的接口，以保持一致性。
#   考虑使用工厂模式来创建不同类型的组件，以进一步解耦组件的创建逻辑。
# 结构
#   组合模式的核心角色包括：

# 组件（Component）:

#   定义了组合中所有对象的通用接口，可以是抽象类或接口。它声明了用于访问和管理子组件的方法，包括添加、删除、获取子组件等。
# 叶子节点（Leaf）:

#   表示组合中的叶子节点对象，叶子节点没有子节点。它实现了组件接口的方法，但通常不包含子组件。
# 复合节点（Composite）:

#   表示组合中的复合对象，复合节点可以包含子节点，可以是叶子节点，也可以是其他复合节点。它实现了组件接口的方法，包括管理子组件的方法。
# 客户端（Client）:

#   通过组件接口与组合结构进行交互，客户端不需要区分叶子节点和复合节点，可以一致地对待整体和部分。

from abc import ABC, abstractmethod


# 这是一个抽象基类Component的定义，用于实现组件模式
class Component(ABC):  # 定义一个名为Component的抽象基类
    @abstractmethod  # 使用装饰器声明operation方法为抽象方法
    def operation(self): ...  # 抽象方法operation，没有任何具体实现，由子类必须实现


class Leaf(Component):

    def __init__(self, name):  # 定义类的初始化方法（构造函数）
        self.name = name  # 将传入的name参数赋值给实例的name属性

    def operation(self):  # 定义一个名为operation的方法
        return (
            "Leaf : " + self.name
        )  # 返回一个字符串，内容为"Leaf :"加上实例属性name的值


class Composite(Component):

    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, component):
        self.children.append(component)

    def remove(self, component):
        self.children.remove(component)

    def operation(self) -> str:
        results = []
        for child in self.children:
            results.append(child.operation())  # 将子组件的操作结果添加到results列表中
        return "Composite : " + self.name + " [ " + " ]".join(results) + " ]"


# 客户端代码
if __name__ == "__main__":
    # 创建叶子节点
    leaf1 = Leaf("Leaf 1")
    leaf2 = Leaf("Leaf 2")
    leaf3 = Leaf("Leaf 3")
    leaf4 = Leaf("Leaf 4")

    # 创建复合节点
    composite1 = Composite("Composite 1")  # 创建一个名为Composite 1的复合节点
    composite1.add(leaf1)  # 将叶子节点leaf1添加到复合节点composite1中
    composite1.add(leaf2)  # 将叶子节点leaf2添加到复合节点composite1中

    composite2 = Composite("Composite 2")  # 创建一个名为Composite 2的复合节点
    composite2.add(leaf3)  # 将叶子节点leaf3添加到复合节点composite2中
    composite2.add(leaf4)  # 将叶子节点leaf4添加到复合节点composite2中

    # 创建根节点
    root = Composite("Root")  # 创建一个名为Root的复合节点
    root.add(composite1)  # 将复合节点composite1添加到根节点root中
    root.add(composite2)  # 将复合节点composite2添加到根节点root中

    # 打印树形结构
    print(root.operation())
    # 输出：Composite : Root [ Composite : Composite 1 [ Leaf : Leaf 1 ] [ Leaf : Leaf 2 ] ] [ Composite : Composite 2 [ Leaf : Leaf 3 ] [ Leaf : Leaf 4 ] ]
