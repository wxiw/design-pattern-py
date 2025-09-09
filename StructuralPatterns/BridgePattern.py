# 两种不同的服务（Service）通过桥接模式（Bridge Pattern）实现解耦。
# 两种服务有自己的行为和属性，但它们都依赖于日志记录器（Logger）和数据库操作（DbOperation）。

# 桥接模式，使用组合或者聚合的形式，代替原来类的继承关系。
# 通过桥接模式，可以将抽象部分与实现部分分离，使它们可以独立地变化。

from abc import ABC, abstractmethod


class Logger(ABC):
    @abstractmethod
    def info(self, msg): ...
    @abstractmethod
    def debug(self, msg): ...


class FileLogger(Logger):
    def info(self, msg):
        print(f"[INFO] {msg}")

    def debug(self, msg):
        print(f"[DEBUG] {msg}")


class ConsoleLogger(Logger):
    def info(self, msg):
        print(f"[INFO] {msg}")

    def debug(self, msg):
        print(f"[DEBUG] {msg}")


class DbOperation(ABC):
    @abstractmethod
    def insert(self, data): ...


class MysqlOperation(DbOperation):
    def insert(self, data):
        print(f"Insert data into MySQL: {data}")


class MongoOperation(DbOperation):
    def insert(self, data):
        print(f"Insert data into MongoDB: {data}")


class Service(ABC):
    @abstractmethod
    def init(self): ...


class EmployeeService(Service):
    def __init__(self, logger: Logger, db: DbOperation):
        self.logger = logger
        self.db = db

    def init(self):
        self.logger.info("EmployeeService initialized")
        self.db.insert({"name": "John", "age": 30})

    def update(self, args):
        if not args or len(args) == 0:
            args = {"name": "Default", "age": 0}
            
        self.logger.debug(f"Update employee with args: {args}")
        # 更新员工逻辑
        self.db.insert(args)
        
class UserService(Service):
    def __init__(self, logger: Logger, db: DbOperation):
        self.logger = logger
        self.db = db

    def init(self):
        self.logger.info("UserService initialized")
        self.db.insert({"username": "admin", "password": "admin"})

    def addUser(self, user):
        if not user or "username" not in user:
            user = {"username": "default", "password": "default"}
        self.logger.debug(f"Add user: {user}")
        # 添加用户逻辑
        self.db.insert(user)
        
if __name__ == "__main__":
    file_logger = FileLogger()
    console_logger = ConsoleLogger()
    
    mysql_db = MysqlOperation()
    mongo_db = MongoOperation()
    
    emp_service = EmployeeService(file_logger, mysql_db)
    emp_service.init()
    emp_service.update({"name": "Alice", "age": 28})
    
    user_service = UserService(console_logger, mongo_db)
    user_service.init()
    user_service.addUser({"username": "johndoe", "password": "123456"})