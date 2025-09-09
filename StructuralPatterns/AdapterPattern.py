# 目标接口（Target）：定义客户需要的接口。
# 适配者类（Adaptee）：定义一个已经存在的接口，这个接口需要适配。
# 适配器类（Adapter）：实现目标接口，并通过组合或继承的方式调用适配者类中的方法，从而实现目标接口。

# 定义一个适配者，已经存在的接口，需要适配目标接口。
# 适配目标接口（Target）：定义客户需要的接口。
# 适配器类（Adapter）：继承目标，构造函数 传入 适配者实例，调用适配者方法，返回目标接口需要的格式。

from abc import ABC, abstractmethod
import random
import json


# 用户服务抽象类

class UserService(ABC):
    # 根据ID查找用户
    # 抽象方法：子类必须实现此方法
    # 返回值类型：dict，包含用户信息的字典
    @abstractmethod
    def findById(self) -> dict: ...

    # 查找所有用户
    # 抽象方法：子类必须实现此方法
    # 返回值类型：list[dict]，用户字典列表
    @abstractmethod
    def findUsers(self) -> list[dict]: ...


class UserServiceImpl(UserService):
    def findById(self) -> dict:
        """
        根据ID查找用户信息的方法
        返回一个包含用户ID和姓名的字典
        """
        return {"id": 1, "name": "John Doe"}

    def findUsers(self) -> list[dict]:

        """
        查找多个用户信息的方法
        生成一个包含10个用户信息的列表，每个用户都有随机ID和格式化的姓名
        返回一个包含用户字典的列表
        """
        list = []  # 创建一个空列表用于存储用户信息
        for i in range(10):
            list.append({"id": random.randint(1, 1000), "name": f"John Doe {i}"})
        return list


# 这是一个抽象基类，定义了用户服务接口
class TargateUserService(ABC):
    """
    目标用户服务抽象基类
    定义了用户服务必须实现的抽象方法
    """
    @abstractmethod
    def getUserById(self) -> str: ...

    @abstractmethod
    def getAllUsers(self) -> str: ...


class UserServiceAdapter(TargateUserService):
    def __init__(self, userService: UserService):
        """
        初始化方法，接收一个UserService实例
        :param userService: UserService类型的服务实例
        """
        self.userService = userService  # 将传入的userService实例赋值给类的userService属性

    def getUserById(self) -> str:
        """
        根据ID获取用户信息，并返回JSON格式的字符串
        :return: JSON格式的用户信息字符串
        """
        return json.dumps(self.userService.findById())
    def getAllUsers(self) -> str:
        """
        获取所有用户信息，并返回JSON格式的字符串
        :return: JSON格式的所有用户信息字符串
        """
        return json.dumps(self.userService.findUsers())

if __name__ == "__main__":
    userService = UserServiceImpl()
    adapter = UserServiceAdapter(userService)
    print(adapter.getUserById())
    print(adapter.getAllUsers())