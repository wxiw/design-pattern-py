class SingleObject:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(SingleObject, cls).__new__(cls)
        return cls._instance

    def showMessage(self):
        print("Hello World!")
    
class SingleObjectLazy:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(SingleObjectLazy, cls).__new__(cls)
        return cls._instance

    def showMessage(self):
        print("Hello World! (Lazy)")
class SingleObjectEager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(SingleObjectEager, cls).__new__(cls)
        return cls._instance

    def showMessage(self):
        print("Hello World! (Eager)")
class SingleObjectStatic:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(SingleObjectStatic, cls).__new__(cls)
        return cls._instance

    def showMessage(self):
        print("Hello World! (Static)")