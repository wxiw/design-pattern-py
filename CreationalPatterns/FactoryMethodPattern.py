from abc import ABC, abstractmethod

# 抽象类（产品），作为工厂方法模式中的产品接口，定义了所有具体产品类必须实现的接口，产品有统一的行为
# 继承抽象类，即为具体的产品类，实现抽象类中定义的抽象方法，从而实现具体的产品行为
# 工厂类，负责创建具体产品类的实例，隐藏了实例化的复杂性，客户端通过工厂类获取产品实例，无需关心具体产品的创建过程
# 最后客户端代码通过工厂类获取产品实例，并调用产品的方法，实现了产品的使用
class Shape(ABC):

    # 使用@abstractmethod装饰器声明一个抽象方法draw
    @abstractmethod
    def draw(self):
        # 抽象方法不需要实现，使用pass关键字作为占位符
        pass # 抽象方法


class Circle(Shape):
    def draw(self):
        print('绘制一个圆形')

class Square(Shape):
    def draw(self):  # 定义一个绘制正方形的方法
        print('绘制一个正方形')  # 输出绘制正方形的提示信息
        
class Triangle(Shape):
    def draw(self):
        print('绘制一个三角形')

# 定义一个名为ShapeFactory的工厂类,实例化之后调用create_shape方法
class ShapeFactory:
    
    def create_shape(self,shape_type):
        if shape_type == "circle":
            return Circle()
        elif shape_type == "square":
            return Square()
        elif shape_type == "triangle":
            return Triangle()
        else:
            raise ValueError(f"未知的形状类型: {shape_type}")

# 简化的工厂方法模式通过静态方法直接调用。
class ShapeFactorySimple:
    @staticmethod
    def create_shape(shape_type):
        if shape_type == "circle":
            return Circle()
        elif shape_type == "square":
            return Square()
        elif shape_type == "triangle":
            return Triangle()
        else:
            raise ValueError(f"未知的形状类型: {shape_type}")



if __name__ == "__main__":
    shape_factory = ShapeFactory()
    circle = shape_factory.create_shape("circle")
    square = shape_factory.create_shape("square")
    triangle = shape_factory.create_shape("triangle")

    circle.draw()  
    square.draw()  
    triangle.draw()  
    
    c = ShapeFactorySimple.create_shape("circle")
    s = ShapeFactorySimple.create_shape("square")
    t = ShapeFactorySimple.create_shape("triangle")
    c.draw()
    s.draw()
    t.draw()