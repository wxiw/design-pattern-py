# 命令模式核心组件说明：
#   命令接口（Command）：定义执行和撤销操作的接口（execute(), undo()）
#   具体命令（ConcreteCommand）：实现命令接口，绑定接收者的特定操作（如TVOnCommand）
#   接收者（Receiver）：实际执行命令的对象（如TV, Light）
#   调用者（Invoker）：存储和触发命令的对象（如RemoteControl）
#   客户端（Client）：创建命令对象并设定其接收者
# 该实现的关键特性：
#   解耦发送者与接收者：遥控器（发送者）无需知道设备（接收者）的具体实现
#   支持撤销操作：通过undo()方法实现操作回滚
#   命令队列：可扩展为批处理命令或定时任务
#   单一职责：每个命令只负责一种操作，符合开闭原则
# 这个示例展示了命令模式在设备控制场景中的典型应用，通过将操作封装为命令对象，实现了请求的参数化、队列化和可撤销性。


# 命令模式示例：智能家居控制
from abc import ABC, abstractmethod


# 命令接口
class Command(ABC):
    @abstractmethod
    def execute(self): ...  # 执行命令

    @abstractmethod
    def undo(self): ...  # 撤销命令


# 接收者：智能家居设备
class TV:
    def turn_on(self):
        return "电视已打开"

    def turn_off(self):
        return "电视已关闭"


class Light:
    def dim(self, level):
        return f"灯光亮度调整至{level}%"

    def turn_off(self):
        return "灯光已关闭"


# 具体命令
class TVOnCommand(Command):
    def __init__(self, tv: TV):
        self.tv = tv
        self.prev_state = False

    def execute(self):
        self.prev_state = True
        return self.tv.turn_on()

    def undo(self):
        if self.prev_state:
            self.prev_state = False
            return self.tv.turn_off()
        return "无法撤销：电视未打开"


class TVOffCommand(Command):
    def __init__(self, tv: TV):
        self.tv = tv
        self.prev_state = True

    def execute(self):
        self.prev_state = False
        return self.tv.turn_off()

    def undo(self):
        if not self.prev_state:
            self.prev_state = True
            return self.tv.turn_on()
        return "无法撤销：电视未关闭"


class LightDimCommand(Command):
    def __init__(self, light: Light):
        self.light = light
        self.prev_level = 100

    def execute(self):
        self.prev_level = 50  # 假设调至50%为默认操作
        return self.light.dim(50)

    def undo(self):
        return self.light.dim(self.prev_level)


# 调用者：遥控器
class RemoteControl:
    def __init__(self):
        self.commands = {}
        self.history = []

    def set_command(self, button_name: str, command: Command):
        self.commands[button_name] = command

    def press_button(self, button_name: str):
        if button_name in self.commands:
            result = self.commands[button_name].execute()
            self.history.append(self.commands[button_name])
            return result
        return "无效按钮"

    def press_undo(self):
        if self.history:
            last_command = self.history.pop()
            return last_command.undo()
        return "无可撤销操作"


# 客户端代码
if __name__ == "__main__":
    # 创建接收者对象
    living_room_tv = TV()
    bedroom_light = Light()

    # 创建命令对象
    tv_on_cmd = TVOnCommand(living_room_tv)
    tv_off_cmd = TVOffCommand(living_room_tv)
    light_dim_cmd = LightDimCommand(bedroom_light)

    # 创建调用者（遥控器）并设置命令
    remote = RemoteControl()
    remote.set_command("电源", tv_on_cmd)
    remote.set_command("关闭", tv_off_cmd)
    remote.set_command("灯光", light_dim_cmd)

    # 执行操作
    print(remote.press_button("电源"))  # 电视已打开
    print(remote.press_button("灯光"))  # 灯光亮度调整至50%
    print(remote.press_undo())  # 灯光亮度调整至100%
    print(remote.press_button("关闭"))  # 电视已关闭
    print(remote.press_undo())  # 电视已打开
