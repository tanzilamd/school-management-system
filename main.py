class Course:
    def __init__(self, course_name):
        self.course_name = course_name


class Student:
    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll

        self.__password = password
        self.enrolled_courses = []


    def get_password(self):
        return self.__password

    def enroll(self, course_name):
        self.enrolled_courses.append(course_name)

    def save_to_file(self):
        with open("students.txt", "a") as file:
            courses_str = ", ".join(self.enrolled_courses)

            record = f"Name: {self.name} | Roll: {self.roll} | Courses: {courses_str}\n"
            file.write(record)


def show_all_students():
    print("\n--- Current Student Records ---")

    with open("students.txt", "r") as file:
        data = file.readlines()
        if not data:
            print("The file is empty.")
        else:
            for line in data:
                print(line.strip())


math_course = Course("Mathematics")
science_course = Course("General Science")


print("Enter Student Details:")
name_input = input("Name: ")
roll_input = input("Roll: ")
pass_input = input("Password: ")


new_student = Student(name_input, roll_input, pass_input)
new_student.enroll(math_course.course_name)
new_student.enroll(science_course.course_name)


new_student.save_to_file()
print(f"{name_input} has been saved to students.txt.")


show_all_students()