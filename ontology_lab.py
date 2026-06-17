# Ontology Classes

class Student:
    def __init__(self, student_id, name, programme, year):
        self.student_id = student_id
        self.name = name
        self.programme = programme
        self.year = year


class Lecturer:
    def __init__(self, lecturer_id, name, specialization):
        self.lecturer_id = lecturer_id
        self.name = name
        self.specialization = specialization


class Course:
    def __init__(self, course_code, title, level):
        self.course_code = course_code
        self.title = title
        self.level = level


class Department:
    def __init__(self, dept_id, name):
        self.dept_id = dept_id
        self.name = name


class Classroom:
    def __init__(self, room_id, room_name, capacity):
        self.room_id = room_id
        self.room_name = room_name
        self.capacity = capacity


# Ontology Objects

# Students
student1 = Student("S001", "Pauline", "Applied Computer Technology", 3)
student2 = Student("S002", "Kimberly", "Applied Computer Technology", 3)
student3 = Student("S003", "Brian", "Software Engineering", 2)
student4 = Student("S004", "Linda", "Information Systems", 2)
student5 = Student("S005", "Kevin", "Computer Science", 1)

# Lecturers
lecturer1 = Lecturer("L001", "Dr. Kibuku", "Software Engineering")
lecturer2 = Lecturer("L002", "Dr. Otieno", "Artificial Intelligence")
lecturer3 = Lecturer("L003", "Dr. Wanjiku", "Database Systems")

# Departments
department1 = Department("D001", "Computer Science")
department2 = Department("D002", "Information Technology")

# Classrooms
classroom1 = Classroom("R001", "Lab A", 40)
classroom2 = Classroom("R002", "Room B12", 60)
classroom3 = Classroom("R003", "Lab C", 35)

# Courses
course1 = Course("APT3010", "Introduction to Artificial Intelligence", 3)
course2 = Course("SWE3040", "Software Engineering Process", 3)
course3 = Course("SFE4015", "Software Configuration Management", 4)
course4 = Course("APT3040", "Database Systems", 3)
course5 = Course("CSC1010", "Introduction to Computing", 1)


# Relationships

# Student enrolled in Course
enrollments = {
    "Pauline": ["APT3010", "SWE3040"],
    "Kimberly": ["APT3010", "APT3040"],
    "Brian": ["SWE3040", "SFE4015"],
    "Linda": ["APT3010"],
    "Kevin": ["CSC1010"]
}

# Lecturer teaches Course
teaching_assignments = {
    "APT3010": "Dr. Otieno",
    "SWE3040": "Dr. Kibuku",
    "SFE4015": "Dr. Kibuku",
    "APT3040": "Dr. Wanjiku",
    "CSC1010": "Dr. Otieno"
}

# Course belongs to Department
course_departments = {
    "APT3010": "Computer Science",
    "SWE3040": "Computer Science",
    "SFE4015": "Computer Science",
    "APT3040": "Information Technology",
    "CSC1010": "Computer Science"
}

# Course taught in Classroom
course_classrooms = {
    "APT3010": "Lab A",
    "SWE3040": "Room B12",
    "SFE4015": "Lab C",
    "APT3040": "Lab A",
    "CSC1010": "Room B12"
}

# Course prerequisites
prerequisites = {
    "SFE4015": "SWE3040"
}

# Courses already completed by students
completed_courses = {
    "Pauline": [],
    "Kimberly": [],
    "Brian": ["SWE3040"],
    "Linda": [],
    "Kevin": []
}


# Reasoning Functions

def get_student_courses(student_name):
    return enrollments.get(student_name, [])


def get_course_lecturer(course_code):
    return teaching_assignments.get(course_code, "No lecturer assigned")


def get_department_courses(department_name):
    courses = []

    for course, department in course_departments.items():
        if department == department_name:
            courses.append(course)

    return courses


def get_students_in_course(course_code):
    students = []

    for student, course_list in enrollments.items():
        if course_code in course_list:
            students.append(student)

    return students


def can_take_course(student_name, course_code):

    if course_code not in prerequisites:
        return f"Yes. {student_name} can take {course_code}"

    required_course = prerequisites[course_code]

    if required_course in completed_courses.get(student_name, []):
        return f"Yes. Prerequisite satisfied: {required_course}"

    return f"No. Missing prerequisite: {required_course}"


# Program Output

print("Courses taken by Pauline:")
for course in get_student_courses("Pauline"):
    print("-", course)

print("\nLecturer teaching SWE3040:")
print("-", get_course_lecturer("SWE3040"))

print("\nCourses in Computer Science Department:")
for course in get_department_courses("Computer Science"):
    print("-", course)

print("\nStudents taking APT3010:")
for student in get_students_in_course("APT3010"):
    print("-", student)

print("\nCan Pauline take SFE4015?")
print(can_take_course("Pauline", "SFE4015"))