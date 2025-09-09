from abc import ABC, abstractmethod
import time
from typing import Dict, Optional


# 抽象主题：远程服务接口
class RemoteService(ABC):
    @abstractmethod
    def get_data(self, query: str) -> Dict:
        ...  # 定义获取数据的方法，返回Dict类型


# 真实主题：远程API服务
class RealRemoteService(RemoteService):
    def get_data(self, query: str) -> Dict:
        # 模拟网络请求延迟
        time.sleep(2)

        # 模拟不同查询返回不同结果
        if query == "user_info":
            return {"status": "success", "data": {"id": 1, "name": "John Doe"}}
        elif query == "product_list":
            return {"status": "success", "data": [{"id": 101, "name": "Laptop"}, {"id": 102, "name": "Mouse"}]}
        else:
            return {"status": "error", "message": "Invalid query"}


# 代理类：远程服务代理
class RemoteServiceProxy(RemoteService):
    def __init__(self, timeout: int = 3):
        self._real_service = RealRemoteService()
        self._cache: Dict[str, Dict] = {}
        self._timeout = timeout

    def get_data(self, query: str) -> Dict:
        # 1. 检查缓存
        if query in self._cache:
            print(f"[缓存命中] 使用缓存数据: {query}")
            return self._cache[query]

        try:
            # 2. 超时控制
            start_time = time.time()
            result = self._real_service.get_data(query)
            elapsed = time.time() - start_time

            if elapsed > self._timeout:
                print(f"[警告] 请求超时: {elapsed:.2f}秒")

            # 3. 缓存结果
            self._cache[query] = result
            print(f"[缓存更新] 存储新数据: {query}")
            return result

        except Exception as e:
            # 4. 错误处理
            return {"status": "error", "message": f"Remote service failed: {str(e)}"}


# 客户端代码
if __name__ == "__main__":
    service = RemoteServiceProxy(timeout=2)

    # 第一次请求（无缓存，正常调用）
    print("第一次请求user_info:")
    print(service.get_data("user_info"))

    # 第二次请求（有缓存，不调用真实服务）
    print("\n第二次请求user_info:")
    print(service.get_data("user_info"))

    # 请求超时场景
    print("\n请求product_list:")
    print(service.get_data("product_list"))
