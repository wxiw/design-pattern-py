# 抽象工厂模式，把工厂也抽象出来了，可以生产不同类型的工厂。每个工厂可以生产不同类型的对象。简单点说是工厂的工厂。

from abc import ABC,abstractmethod
    
class Shape(ABC):
    @abstractmethod
    def draw(self):
        ...

class Color(ABC):
    @abstractmethod
    def fill(self):
        ...

class AbstractFactory(ABC):
    @abstractmethod
    def getShape(self,shape_type:str) -> Shape:
        ...

    @abstractmethod
    def getColor(self, color_type:str) -> Color:
        ...


class Red(Color):
    def fill(self):  # 定义一个名为fill的方法，属于某个类的实例方法
        print("填充红色")  # 打印输出"填充红色"，表示执行填充红色的操作


class Blue(Color):
    def fill(self):
        print("填充蓝色")


class Green(Color): 
    def fill(self):
        print("填充绿色")


class Circle(Shape):
    def draw(self):
        print("绘制圆形")


class Square(Shape):
    
    def draw(self):
        print("绘制正方形")
        
class Rectangle(Shape):
    
    def draw(self):
        print("绘制矩形")



class ColorFactory(AbstractFactory):
    
    def getColor(self, color:str)->Color:
        if color == "RED":
            return Red()
        elif color == "BLUE":
            return Blue()
        elif color == "GREEN":
            return Green()
        else:
            raise ValueError(f"未知的颜色: {color}")
    def getShape(self, shape: str) -> Shape:
        raise NotImplementedError("ColorFactory不支持形状创建")

class ShapeFactory(AbstractFactory):
    
    def getShape(self,shape:str)->Shape:
        if shape == "CIRCLE":
            return Circle()
        elif shape == "SQUARE":
            return Square()
        elif shape == "RECTANGLE":
            return Rectangle()
        else:
            raise ValueError(f"未知的形状: {shape}")
    def getColor(self, color: str) -> Color:
        raise NotImplementedError("ShapeFactory不支持颜色创建")


class FactoryProducer:
    @staticmethod
    def getFactory(factoryType:str)->AbstractFactory:
        if factoryType.upper() == "SHAPE":
            return ShapeFactory()
        elif factoryType.upper() == "COLOR":
            return ColorFactory()
        else:
            raise ValueError(f"未知的工厂类型: {factoryType}")
        
if __name__ == "__main__":
    shapeFactory = FactoryProducer.getFactory("SHAPE")
    shape1 = shapeFactory.getShape("CIRCLE")

    shape1.draw()

    colorFactory = FactoryProducer.getFactory("COLOR")
    color1 = colorFactory.getColor("RED")
    color1.fill()
