class Student: 
    def __init__(self,name):
        self.name = name
        self.grades = []

    def add_grade(self,grade):
        self.grades.append(grade)
        return(self.grades)

    def compute_avg(self):
        if len(self.grades) == 0:
            return 0
        else:
            return sum(self.grades) / len(self.grades)


first = Student("Cate")
first.add_grade(20)
first.add_grade(10)
first.add_grade(13)
second = Student("Saad")
second.add_grade(1)
second.add_grade(3)
second.add_grade(4)

print(second.name,second.grades, second.compute_avg())