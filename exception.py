class AdultException(Exception):
    def __init__(self,msg):
        self.msg=msg
    def handle(self):
        print(self.msg)


class Person:
    def __init__(self,name,age):
        self.name =name
        self.age=age
    def handle(self):
        print(self.msg)
    def get_minor_age(self):
        try:
            if self.age<18:
                print("He is minor")
            else:
                raise AdultException('He is an adult')
        except AdultException as e:
            e.handle()
        finally:
            print("This is finally block")


p = Person("Lavnaya",28)
p.get_minor_age()