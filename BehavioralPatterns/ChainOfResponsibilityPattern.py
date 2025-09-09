# 代码解释：
#   抽象处理者(Approver)：定义了处理请求的接口，包含设置下一个处理者的方法
# 具体处理者：
#   DepartmentManager：处理<=1000元的请求
#   FinanceDirector：处理<=5000元的请求
#   GeneralManager：处理<=10000元的请求
# 责任链构建：通过set_next方法形成链式结构
# 请求处理：当一个处理者无法处理请求时，会将其传递给下一个处理者


# 责任链模式示例：采购审批流程
from abc import ABC, abstractmethod


# 抽象处理者
class Approver(ABC):
    def __init__(self):
        self._next_approver = None

    # 设置下一个审批者
    def set_next(self, approver):
        self._next_approver = approver
        return approver

    @abstractmethod
    def process_request(self, amount):
        pass


# 具体处理者：部门经理
class DepartmentManager(Approver):
    def process_request(self, amount):
        if amount <= 1000:
            return f"部门经理批准了{amount}元采购请求"
        elif self._next_approver:
            return self._next_approver.process_request(amount)
        return "无人批准该采购请求"


# 具体处理者：财务总监
class FinanceDirector(Approver):
    def process_request(self, amount):
        if amount <= 5000:
            return f"财务总监批准了{amount}元采购请求"
        elif self._next_approver:
            return self._next_approver.process_request(amount)
        return "无人批准该采购请求"


# 具体处理者：总经理
class GeneralManager(Approver):
    def process_request(self, amount):
        if amount <= 10000:
            return f"总经理批准了{amount}元采购请求"
        elif self._next_approver:
            return self._next_approver.process_request(amount)
        return "无人批准该采购请求"


# 客户端代码
if __name__ == "__main__":
    # 创建审批者
    dept_manager = DepartmentManager()
    finance_dir = FinanceDirector()
    general_mgr = GeneralManager()

    # 构建责任链：部门经理 -> 财务总监 -> 总经理
    dept_manager.set_next(finance_dir).set_next(general_mgr)

    # 测试不同金额的采购请求
    print(dept_manager.process_request(800))  # 部门经理批准
    print(dept_manager.process_request(3000))  # 财务总监批准
    print(dept_manager.process_request(7000))  # 总经理批准
    print(dept_manager.process_request(15000))  # 无人批准
