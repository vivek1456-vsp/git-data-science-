# Smart Student Performance Analyzer

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks  # list of marks
        self.total = 0
        self.percentage = 0
        self.grade = ""

    def calculate_result(self):
        self.total = sum(self.marks)
        self.percentage = self.total / len(self.marks)
        self.grade = self.assign_grade()

    def assign_grade(self):
        if self.percentage >= 90:
            return "A+"
        elif self.percentage >= 80:
            return "A"
        elif self.percentage >= 70:
            return "B"
        elif self.percentage >= 60:
            return "C"
        else:
            return "D"

    def display(self):
        print("\n-----------------------------")
        print(f"Name       : {self.name}")
        print(f"Roll No    : {self.roll}")
        print(f"Marks      : {self.marks}")
        print(f"Total      : {self.total}")
        print(f"Percentage : {self.percentage:.2f}%")
        print(f"Grade      : {self.grade}")
        print("-----------------------------")


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        student.calculate_result()
        self.students.append(student)

    def show_all(self):
        for student in self.students:
            student.display()

    def class_average(self):
        total_percentage = sum(s.percentage for s in self.students)
        avg = total_percentage / len(self.students)
        print(f"\nClass Average Percentage: {avg:.2f}%")

    def topper(self):
        top_student = max(self.students, key=lambda s: s.percentage)
        print(f"\n🏆 Topper: {top_student.name} ({top_student.percentage:.2f}%)")


# Main Program
manager = StudentManager()

while True:
    print("\n===== Smart Student Analyzer =====")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Show Class Average")
    print("4. Show Topper")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        roll = int(input("Enter roll number: "))
        marks = list(map(int, input("Enter 3 subject marks separated by space: ").split()))

        student = Student(name, roll, marks)
        manager.add_student(student)

    elif choice == "2":
        manager.show_all()

    elif choice == "3":
        manager.class_average()

    elif choice == "4":
        manager.topper()

    elif choice == "5":
        print("Exiting... Thank You!")
        break

    else:
        print("Invalid choice!")
