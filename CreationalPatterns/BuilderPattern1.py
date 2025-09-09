# 工作中常用的设计模式，建造者模式，用于创建复杂对象
# 适用于对象具有多个可选参数的情况
# 通过链式调用设置参数，最后调用build()方法创建对象
# 这种方式可以避免构造函数参数过多的问题，提高代码的可读性
# 同时可以对参数进行校验，确保创建的对象符合预期
# 适用于需要创建不可变对象的场景
# 例如：RabbitMQ客户端，需要设置多个参数，包括服务器地址、端口、用户名、密码、工作模式、交换机名称、队列名称、是否持久化、连接超时时间等
# 通过建造者模式，可以方便地设置这些参数，并创建RabbitMQ客户端对象
# 创建对象，写一个内部类Builder，这个内部类可以被外部访问，但是不能被实例化
# Builder类中包含所有参数的设置方法，返回self以支持链式调用
# Builder类中包含一个build()方法，返回创建最终的对象
# 最终的对象类包含一个私有的构造函数，接收Builder实例作为参数
# 通过Builder实例获取所有参数，并进行初始化
class RabbitMQClient:
    """
    RabbitMQ客户端类，用于与RabbitMQ消息队列进行交互
    """

    class Builder:
        """
        RabbitMQClient的构建器类，采用建造者模式来创建RabbitMQClient实例
        使用建造者模式可以方便地创建具有多个配置参数的复杂对象，同时保持代码的清晰和可维护性
        """
        # 类变量，设置默认配置值
        __host = "localhost"  # RabbitMQ服务器地址，默认为localhost
        __port = 5672  # RabbitMQ服务器端口，默认为5672
        __username = "guest"  # 默认用户名，默认为guest
        __password = "guest"  # 默认密码，默认为guest
        __mode = 1  # 工作模式，1为工作队列模式，2为路由模式，默认为1
        __exchange = None  # 交换机名称，默认为None
        __queue = None  # 队列名称，默认为None
        __isDurable = False  # 是否持久化，默认为False
        __connectionTimeout = 30  # 连接超时时间(秒)，默认为30秒

        def setHost(self, host):
            """设置RabbitMQ服务器地址"""
            self.__host = host
            return self  # 返回self以支持链式调用

        def setPort(self, port):
            """设置RabbitMQ服务器端口"""
            self.__port = port
            return self  # 返回self以支持链式调用

        def setUsername(self, username):
            """设置RabbitMQ用户名"""
            self.__username = username
            return self  # 返回self以支持链式调用

        def setPassword(self, password):
            """设置RabbitMQ密码"""
            self.__password = password
            return self  # 返回self以支持链式调用

        def setMode(self, mode):
            """
            设置工作模式
            1: 工作队列模式
            2: 路由模式
            """
            self.__mode = mode
            return self  # 返回self以支持链式调用

        def setExchange(self, exchange):
            """设置交换机名称"""
            self.__exchange = exchange
            return self  # 返回self以支持链式调用

        def setQueue(self, queue):
            """设置队列名称"""
            self.__queue = queue
            return self  # 返回self以支持链式调用

        def setDurable(self, isDurable):
            """设置是否持久化"""
            self.__isDurable = isDurable
            return self  # 返回self以支持链式调用

        def setConnectionTimeout(self, connectionTimeout):
            """设置连接超时时间"""
            self.__connectionTimeout = connectionTimeout
            return self  # 返回self以支持链式调用

        def build(self) -> "RabbitMQClient":
            """
            构建RabbitMQClient实例
            根据不同模式进行参数校验
            """
            # 工作队列模式(1)的参数校验
            if self.__mode == 1:
                if self.__exchange != None:
                    raise RuntimeError("工作队列模式无需设计交换机")
                if self.__queue == None or self.__queue.strip() == "":
                    raise RuntimeError("工作队列模式必须指定队列名称")
                if self.__isDurable == False:
                    raise RuntimeError("工作队列模式必须开始数据持久化")
            # 路由模式(2)的参数校验
            elif self.__mode == 2:
                if self.__exchange == None or self.__exchange.strip() == "":
                    raise RuntimeError("路由模式请设置交换机")
                if self.__queue != None:
                    raise RuntimeError("路由模式无需设置队列名称")
            return RabbitMQClient(self)

    def __init__(self, builder: Builder):
        """
        RabbitMQClient的初始化方法
        :param builder: Builder实例，包含所有配置参数
        """
        pass

    def sendMessage(self, msg):
        """
        发送消息方法
        :param msg: 要发送的消息内容
        """
        print(f"RabbitMQClient 发送消息: {msg}")


if __name__ == "__main__":
    mqClient = (
        RabbitMQClient.Builder()
        .setHost("localhost")
        .setPort(5672)
        .setUsername("guest")
        .setPassword("guest")
        .setMode(1)
        .setQueue("task_queue")
        .setDurable(True)
        .build()
    )
    mqClient.sendMessage("Hello, World!111")
    mqClient2 = (
        RabbitMQClient.Builder()
        .setHost("localhost")
        .setPort(5672)
        .setUsername("guest")
        .setPassword("guest")
        .setMode(2)
        .setExchange("logs")
        .build()
    )
    mqClient2.sendMessage("Hello, World!222")
