"""Create a class Employee with: (3 Marks)
• Private variable __salary = 50000
• Method increment() → salary += 10000
• Method deduct() → salary -= 5000
• Method get_salary() → print salary
Create 2 objects and call all methods on both."""""

class Employee:
    def salary(self):
        self.__salary = 50000
    
    def increment(self):
        self.__salary +=10000
    def decrement(self):
        self.__salary -=5000
    
    def get_salary(self):
        print(self.__salary)

e1 = Employee()
e2 = Employee()

e1.increment()
e1.decrement()
e1.get_salary()

e2.increment()
e2.decrement()
e2.get_salary()