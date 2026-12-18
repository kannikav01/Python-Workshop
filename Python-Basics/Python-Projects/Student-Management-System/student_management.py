class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for s in self.students:
            if s.roll_no == student.roll_no:
                print("Roll number already exists!")
                return

        self.students.append(student)
        print("Student added successfully!")

    def display_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            student.display()
            print("----------------")

    def search_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student

        return None

    def delete_student(self, roll_no):
        student = self.search_student(roll_no)

        if student:
            self.students.remove(student)
            print("Student deleted successfully!")
        else:
            print("Student not found!")  
             
manager = StudentManager()

s1 = Student(101, "Kannika", 85)
s2 = Student(102, "Anu", 90)
s3 = Student(103, "Rahul", 75)

manager.add_student(s1)
manager.add_student(s2)
manager.add_student(s3)

print("\nAll Students:")
manager.display_students()

print("\nSearching for student 102:")
result = manager.search_student(102)

if result:
    result.display()
else:
    print("Student not found!")

print("\nDeleting student 103:")
manager.delete_student(103)

print("\nUpdated Student List:")
manager.display_students()     