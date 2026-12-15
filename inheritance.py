class Vehicle:
    def generic_usage(self):
        print("Used for transportation")


class Car(Vehicle):
    def __init__(self,):
        print("I am car")
        self.wheels=3
        self.root ="yes"
    def specific_usage(self):
        print("I am use ful for vacation and work transportation")

class MotorCycle(Vehicle):
    def __init__(self):
        self.wheels=2
        self.root="no"
        print("I am motor cycle")

    def specific_usage(self):
        print("I am used for racing and long rides")


c= Car()
c.generic_usage()

print(issubclass(Car,MotorCycle))
print(isinstance(c,Vehicle))