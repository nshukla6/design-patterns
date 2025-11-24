class MyClass:
    _instance=None

    @staticmethod
    def get_instance():
        if MyClass._instance is None:
            MyClass._instance = MyClass()
        return MyClass._instance




o1 = MyClass.get_instance()
o2 = MyClass.get_instance()
o3 = MyClass.get_instance()

print(o1 is o2 is o3)



