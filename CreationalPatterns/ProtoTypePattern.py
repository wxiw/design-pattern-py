# 关于深拷贝和浅拷贝
import copy

class Prototype:
    def __init__(self):
        self._objects = {}

    def register_object(self, name, obj):
        self._objects[name] = obj

    def unregister_object(self, name):
        del self._objects[name]

    def clone(self, name, **attr):
        found = self._objects.get(name)
        if not found:
            raise ValueError(f"未找到对象: {name}")
        obj = copy.deepcopy(found)
        obj.__dict__.update(attr)
        return obj

class Car:
    def __init__(self):
        self.name = "Skylark"
        self.color = "Red"
        self.options = "Ex"

    def __str__(self):
        return f"{self.name} {self.color} {self.options}"

c = Car()
prototype = Prototype()
prototype.register_object("skylark", c)

c1 = prototype.clone("skylark", color="Blue")
print(c1)
# Skylark Blue Ex
c2 = prototype.clone("skylark", options="EL")
print(c2)
# Skylark Red EL