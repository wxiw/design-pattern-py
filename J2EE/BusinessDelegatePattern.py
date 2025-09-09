# 模式定义
# 业务代表模式
#   业务代表模式是一种结构型设计模式，用于解耦表示层与业务逻辑层，通过引入一个中间层（业务代表）统一处理与业务服务的交互，降低系统耦合度并提高可维护性。

# 核心角色
#   客户端（Client）：表示层组件（如UI），通过业务代表获取服务
#   业务代表（Business Delegate）：协调客户端与业务服务的交互，封装服务调用细节
#   业务服务（Business Service）：实际提供业务逻辑的服务类
#   服务定位器（Service Locator）：管理服务实例的查找与缓存，优化服务获取过程

from abc import ABC, abstractmethod


# 业务服务接口
class BusinessService:
    @abstractmethod
    def execute(self, data): ...


# 具体业务服务：订单服务
class OrderService(BusinessService):
    def execute(self, order_data):
        print(f"处理订单: {order_data}")
        return {"status": "success", "order_id": "ORD12345", "data": order_data}


# 具体业务服务：支付服务
class PaymentService(BusinessService):
    def execute(self, payment_data):
        print(f"处理支付: {payment_data}")
        return {
            "status": "success",
            "transaction_id": "TRAN67890",
            "data": payment_data,
        }


# 服务定位器：管理服务实例的创建与缓存
class ServiceLocator:
    def __init__(self):
        self.services = {"order": OrderService(), "payment": PaymentService()}
        self.cache = {}

    def get_service(self, service_type):
        # 优先从缓存获取服务实例
        if service_type in self.cache:
            return self.cache[service_type]

        # 查找并缓存服务实例
        service = self.services.get(service_type)
        if service:
            self.cache[service_type] = service
        return service


# 业务代表：作为客户端与服务层的中间层
class BusinessDelegate:
    def __init__(self):
        self.service_locator = ServiceLocator()
        self.current_service = None

    def set_service_type(self, service_type):
        self.current_service = self.service_locator.get_service(service_type)

    def do_task(self, data):
        if not self.current_service:
            raise ValueError("未设置服务类型")
        return self.current_service.execute(data)


# 客户端：表示层组件
class Client:
    def __init__(self, delegate):
        self.delegate = delegate

    def process_order(self, order_data):
        self.delegate.set_service_type("order")
        return self.delegate.do_task(order_data)

    def process_payment(self, payment_data):
        self.delegate.set_service_type("payment")
        return self.delegate.do_task(payment_data)


# 运行示例
if __name__ == "__main__":
    # 创建业务代表和客户端
    business_delegate = BusinessDelegate()
    client = Client(business_delegate)

    # 处理订单
    order_result = client.process_order(
        {"product_id": "PROD-123", "quantity": 2, "user_id": "USER-456"}
    )
    print(f"订单处理结果: {order_result}")

    # 处理支付
    payment_result = client.process_payment(
        {"order_id": "ORD12345", "amount": 299.99, "method": "credit_card"}
    )
    print(f"支付处理结果: {payment_result}")
