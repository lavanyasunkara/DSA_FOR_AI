class Animal:
    def __init__(self,habitat):
        self.habitat=habitat
    def print_habitat(self):
        print(self.habitat)

    def sound(self):
        print("It makes some animal sound")


class Dogs(Animal):
    def __init__(self):
        super().__init__("Kennel")

    def sound(self):
        print("Bow Bow")

d = Dogs()
d.print_habitat()
d.sound()
a = Animal("Forest")
a.print_habitat()
a.sound()