class Teacher:
   def teachers_action(self):
       print("I can teach")

class Student:
    def student_action(self):
        print("I can study")

class Youtuber:
    def youtuber_action(self):
        print("I can code and teach")

class Person(Teacher,Student,Youtuber):
    pass


p = Person()
p.student_action()
p.youtuber_action()
p.teachers_action()






