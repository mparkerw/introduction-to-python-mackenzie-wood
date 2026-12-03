print("Step 1")
def read_rows(path):
    grades = []
    name = ""
    tup = ()
    ints = []
    with open(path,encoding="utf-8") as s:
        for line in s.readlines()[1:]:
            line = line.strip().split(",")
            if line == ['']:
                continue
            else:
                try:
                    name = line.pop(0)
                    if len(line) != 3:
                        print("Skipped line:",name,line)
                    else:
                        for num in line:
                            num = int(num)
                            ints.append(num)
                        tup = (name,ints)
                        grades.append(tup)
                        ints = []
                except ValueError:
                    print("Skipped line:",name, line)
                    ints = []
        return(grades)

rows = read_rows("students.txt")

#Printing a new line for output cleanliness 
print("\nStep 2")

class Student:
    def __init__(self,name,grades):
        self.name = name
        self.grades = grades

    def average(self):
        return(sum(self.grades)/len(self.grades))

    def best_grades(self):
        return(max(self.grades))

students = []
single_student = ""
for student in rows:
    single_student = Student(student[0],student[1])
    students.append(single_student)

for i in range(len(students)):
    print(f"{students[i].name:<6} {students[i].average():>6.1f} {students[i].best_grades()}")

#Printing a new line for output cleanliness 
print("\nStep 3")

def class_average(students_list):
    "Returns the average of the entire class over 3 subjects"
    total = 0
    for i in range(len(students_list)):
        total += students_list[i].average()
        #print(students[i].average(), total)
    return(total / len(students_list))

print(f"Class Average: {class_average(students):.2f}")

def top_student(students_list):
    """Returns the student with the highest average"""
    top = max(students_list,key=lambda s:s.average())
    return top.name

print(f"Top Student: {top_student(students)}")

def subject_average(students_list,i):
    subject_grades = []

    for n in students_list:
        subject_grades.append(n.grades[i])
    avg = sum(subject_grades) / len(subject_grades)
    return (avg)

print(f"Math Average: {subject_average(students,0):.2f}")

#Printing a new line for output cleanliness 
print("\nStep 4")

avg_about_12 = [s.name for s in students if s.average() > 12]
print(f"Passed: {avg_about_12}")

avg_dict = {s.name: round(s.average(),1) for s in students}
print(f"Averages: {avg_dict}")

has_grade_below_10 = {s.name for s in students if min(s.grades) < 10}
print(f"Has grade < 10: {has_grade_below_10}")