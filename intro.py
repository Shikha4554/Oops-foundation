from abc import ABC, abstractmethod
# class P:
#     def __init__(self):
#         print("A class")
# class C(P):
#     def __init__(self):
#         super().__init__()
#         print("B")
# obj=C()
class Car(ABC):
    @abstractmethod
    def start(self):
        pass
class BMW(Car):
    def start(self):
        print("Start")
b=BMW()
b.start()