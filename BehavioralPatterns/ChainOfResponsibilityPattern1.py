# 责任链模式示例：日志系统
from abc import ABC, abstractmethod

# 日志级别常量
DEBUG = 1
INFO = 2
WARNING = 3
ERROR = 4


# 抽象日志处理器
class Logger(ABC):
    def __init__(self, level):
        self.level = level
        self.next_logger = None

    # 设置下一个处理器
    def set_next(self, next_logger):
        self.next_logger = next_logger
        return next_logger

    @abstractmethod
    def write(self, message): ...

    # 日志处理核心方法
    def log(self, level, message):
        if self.level <= level:
            self.write(message)
        if self.next_logger:
            self.next_logger.log(level, message)


# 控制台日志处理器
class ConsoleLogger(Logger):
    def write(self, message):
        print(f"[控制台日志] {message}")


# 文件日志处理器
class FileLogger(Logger):
    def write(self, message):
        # 实际应用中这里会写入文件
        print(f"[文件日志] {message}")


# 错误日志处理器
class ErrorLogger(Logger):
    def write(self, message):
        # 实际应用中这里会写入错误日志文件并发送告警
        print(f"[错误日志] {message} (已发送邮件告警)")


# 客户端代码
if __name__ == "__main__":
    # 创建各级日志处理器
    console_logger = ConsoleLogger(DEBUG)
    file_logger = FileLogger(INFO)
    error_logger = ErrorLogger(ERROR)

    # 构建责任链：控制台(DEBUG) -> 文件(INFO) -> 错误(ERROR)
    console_logger.set_next(file_logger).set_next(error_logger)

    # 测试不同级别的日志
    print("===== 调试信息测试 ====")
    console_logger.log(DEBUG, "这是调试信息")  # 仅控制台输出

    print("\n===== 普通信息测试 ====")
    console_logger.log(INFO, "系统启动成功")  # 控制台+文件输出

    print("\n===== 警告信息测试 ====")
    console_logger.log(WARNING, "内存使用率超过阈值")  # 控制台+文件输出

    print("\n===== 错误信息测试 ====")
    console_logger.log(ERROR, "数据库连接失败")  # 控制台+文件+错误告警输出
