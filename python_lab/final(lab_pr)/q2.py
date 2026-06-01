class employee():
    def __init__(self,salary):
        self.salary=salary
    def calculate_bonuse(self):
        bonuse=10
class manager (employee):
    def calculate_bonuse(self):
        employee.calculate_bonuse(self)
        bonuse=20
        total_salary=self.salary +(self.salary*bonuse)/100
        print(total_salary)
class developer (employee):
    def calculate_bonuse(self):
        employee.calculate_bonuse(self)
        bonuse=10
        total_salary=self.salary +(self.salary*bonuse)/100
        print(total_salary)
p1=manager(700000)
p1.calculate_bonuse()
p2=developer(1000000)
p2.calculate_bonuse()