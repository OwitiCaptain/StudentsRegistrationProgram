class Student:

    total_students = 0

    def __init__(self, name, age, course, gpa):
        """Initializes a new student object."""
        self.name = name
        self.age = age
        self.course = course
        self.gpa = gpa
        # Increase student by 1
        Student.total_students += 1

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Course: {self.course}, GPA: {self.gpa}"


def get_student_input():
    """Prompts the user for student details and returns them."""
    name = input("Enter student name: ")
    while True:
        try:
            age = int(input("Enter student age: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number for age.")
    course = input("Enter student's course: ")
    while True:
        try:
            gpa = float(input("Enter student's GPA: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number for GPA.")
    return name, age, course, gpa


def main():
    """Main function to run the student registration program."""
    students = []

    while True:
        print("\n--- Student Registration System ---")
        print("1. Add a new student")
        print("2. View all students")
        print("3. View total number of students")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            name, age, course, gpa = get_student_input()
            new_student = Student(name, age, course, gpa)
            students.append(new_student)
            print(f"Student '{name}' added successfully!")

        elif choice == '2':
            if not students:
                print("No students have been registered yet.")
            else:
                print("\n--- Registered Students ---")
                for student in students:
                    print(student)

        elif choice == '3':
            print(f"Total students registered: {Student.total_students}")

        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()