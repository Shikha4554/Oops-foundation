from abc import ABC, abstractmethod

class Vehicle(ABC):#abstract class

    @abstractmethod
    def start_engine(self):
        print("Engine has started")

    def stop_engine(self):
        print("Engine is off")

    def check_lights(self):
        print("Lights are checked")

class Bike(Vehicle):#concrete class 
    def start_engine(self):
        print("Engine has started")

    def stop_engine(self):
        print("Engine is off")

    def check_lights(self):
        print("Lights are checked")

b1=Bike()
b1.check_lights()