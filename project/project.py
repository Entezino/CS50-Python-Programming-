import json
import re
import os


# ===========================
#       EXCEPTIONS
# ===========================

class ValidationError(Exception):
    """Raised when input data is invalid (bad email, ID, etc.)."""
    pass


class AuthenticationError(Exception):
    """Raised when login fails."""
    pass


class EnrollmentError(Exception):
    """Raised for enrollment-related problems."""
    pass


class DataAccessError(Exception):
    """Raised when loading/saving data fails."""
    pass


# ===========================
#       VALIDATORS
# ===========================

EmailPattern = re.compile(r'^[\w\.-]+@[\w\.-]+\.edu$')
StudentIdPattern = re.compile(r'^S\d{4}$')
ProfessorIdPattern = re.compile(r'^P\d{4}$')
CourseCodePattern = re.compile(r'^[A-Z]{2,4}\d{3}$')
PasswordPattern = re.compile(r'^(?=.*[A-Za-z])(?=.*\d).{6,}$')


def Validate_email(email: str) -> None:
    if not EmailPattern.match(email):
        raise ValidationError("Invalid email format.")

def validate_course_code(code: str) -> None:
    if not CourseCodePattern.match(code):
        raise ValidationError("Invalid course code format (expected e.g. CS101).")


def validate_password(password: str) -> None:
    if not PasswordPattern.match(password):
        raise ValidationError("Password must be at least 6 characters and contain both letters and digits.")


def validate_user_id(user_id: str) -> None:
    if not (StudentIdPattern.match(user_id) or ProfessorIdPattern.match(user_id)):
        raise ValidationError("Invalid user ID format (expected student e.g. S1001 or professor e.g. P1001).")



# ===========================
#          Entities
# ===========================



class User:
    def __init__(self, user_id, name, email, password):
        validate_user_id(user_id)
        Validate_email(email)
        validate_password(password)

        self.user_id = user_id
        self.name = name
        self.email = email
        self.password = password


class Student(User):
    def __init__(self, user_id, name, email, password, major, year):
        super().__init__(user_id, name, email, password)
        self.major = major
        self.year = year
        self.enrolled_courses = []
        self.grades = {}

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "email": self.email,
            "name" : self.name, 
            "password": self.password,
            "major": self.major,
            "year": self.year,
            "enrolled_courses": self.enrolled_courses,
            "grades": self.grades,
        }   
    
    @classmethod
    def from_dict(cls, data):
        stu = cls(
            data["user_id"],
            data["name"],
            data["email"],
            data["password"],
            data["major"],
            data["year"],
        )
        stu.enrolled_courses = data.get("enrolled_courses", [])
        stu.grades = data.get("grades", {})
        return stu
    

class Professor(User):
    def __init__(self, user_id, name, email, password, department):
        super().__init__(user_id, name, email, password)
        self.department = department
        self.courses_teaching = [] 


    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "password": self.password,
            "department": self.department,
            "courses_teaching": self.courses_teaching,
        }

    @classmethod
    def from_dict(cls, data):
        prof = cls(
            data["user_id"],
            data["name"],
            data["email"],
            data["password"],
            data["department"],
        )
        prof.courses_teaching = data.get("courses_teaching", [])
        return prof
    


class Course:
    def __init__(self, course_code, title, professor_id, capacity, schedule):
        validate_course_code(course_code)

        self.course_code = course_code
        self.title = title
        self.professor_id = professor_id
        self.capacity = capacity
        self.schedule = schedule
        self.enrolled_students = []  

    def to_dict(self):
        return {
            "course_code": self.course_code,
            "title": self.title,
            "professor_id": self.professor_id,
            "capacity": self.capacity,
            "schedule": self.schedule,
            "enrolled_students": self.enrolled_students,
        }

    @classmethod
    def from_dict(cls, data):
        course = cls(
            data["course_code"],
            data["title"],
            data["professor_id"],
            data["capacity"],
            data["schedule"],
        )
        course.enrolled_students = data.get("enrolled_students", [])
        return course



# ===========================
#     UNIVERSITY SYSTEM
# ===========================
 

class UniversitySystem:
    def __init__(self, data_file="data.json"):
        self.data_file = data_file
        self.students = {}
        self.professors = {}
        self.courses = {}

        self.load()

    
    def load(self):
        if not os.path.exists(self.data_file):
            return 
        
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                raw = json.load(f)
        except OSError as e:
            raise DataAccessError(f"Error reading data file: {e}")
        except json.JSONDecodeError:
            raise DataAccessError("Data file is corrupted (invalid JSON).")


        for sid, sdata in raw.get("students", {}).items():
            self.students[sid] = Student.from_dict(sdata)

        for pid, pdata in raw.get("professors", {}).items():
            self.professors[pid] = Professor.from_dict(pdata)

        for code, cdata in raw.get("courses", {}).items():
            self.courses[code] = Course.from_dict(cdata)       


    def save(self):
        data = {
            "students": {sid: stu.to_dict() for sid, stu in self.students.items()},
            "professors": {pid: prof.to_dict() for pid, prof in self.professors.items()},
            "courses": {code: course.to_dict() for code, course in self.courses.items()},
        }
        try:
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except OSError as e:
            raise DataAccessError(f"Error writing data file: {e}")
        
    
        # ---------- ID generation ----------

    def _next_student_id(self) -> str:
        base = 1001 + len(self.students)
        return f"S{base}"

    def _next_professor_id(self) -> str:
        base = 1001 + len(self.professors)
        return f"P{base}"
    

         # ---------- Registration ----------

    def _email_exists(self, email: str) -> bool:
        for s in self.students.values():
            if s.email == email:
                return True
        for p in self.professors.values():
            if p.email == email:
                return True
        return False

    def register_student(self, name, email, password, major, year):
        if self._email_exists(email):
            raise ValidationError("Email already in use.")
        student_id = self._next_student_id()
        student = Student(student_id, name, email, password, major, year)
        self.students[student_id] = student
        self.save()
        return student   

    def register_professor(self, name, email, password, department):
        if self._email_exists(email):
            raise ValidationError("Email already in use.")
        prof_id = self._next_professor_id()
        professor = Professor(prof_id, name, email, password, department)
        self.professors[prof_id] = professor
        self.save()
        return professor


            # ---------- Authentication ----------

    def authenticate_student(self, email, password) -> Student:
        for student in self.students.values():
            if student.email == email and student.password == password:
                return student
        raise AuthenticationError("Invalid student email or password.")

    def authenticate_professor(self, email, password) -> Professor:
        for prof in self.professors.values():
            if prof.email == email and prof.password == password:
                return prof
        raise AuthenticationError("Invalid professor email or password.")


            # ---------- Courses ----------

    def add_course(self, course_code, title, professor_id, capacity, schedule):
        validate_course_code(course_code)
        if course_code in self.courses:
            raise ValidationError("Course code already exists.")
        if professor_id not in self.professors:
            raise ValidationError("Professor ID does not exist.")

        course = Course(course_code, title, professor_id, capacity, schedule)
        self.courses[course_code] = course
        self.professors[professor_id].courses_teaching.append(course_code)
        self.save()
        return course

    def list_courses(self):
        return list(self.courses.values())
    

    def assign_grade(self, professor: Professor, course_code: str, student_id: str, grade: str):
        course_code = course_code.upper()
        student_id = student_id.strip()        
        if course_code not in self.courses:
            raise ValidationError("Course not found.")
        
        course = self.courses[course_code]

        if course.professor_id != professor.user_id:
            raise AuthenticationError("You are not allowed to grade this course.")

        if student_id not in self.students:
            raise ValidationError("Student ID not found.")        

        if student_id not in course.enrolled_students:
            raise EnrollmentError("This student is not enrolled in this course.")
        
        grade = grade.strip().upper()
        
        allowed_grades = {
            "A", "A-", "B+", "B", "B-",
            "C+", "C", "C-", "D", "F"
        }
        if grade not in allowed_grades:
            raise ValidationError("Invalid grade. Use A, A-, B+, B, B-, C+, C, C-, D, or F.")

        # Store grade on the student
        
        student = self.students[student_id]

        student.grades[course_code] = grade

        self.save()
        
    def enroll_student_in_course(self, student: Student, course_code: str):
        course_code = course_code.upper()
        if course_code not in self.courses:
            raise EnrollmentError("Course not found.")

        course = self.courses[course_code]

        if student.user_id in course.enrolled_students:
            raise EnrollmentError("You are already enrolled in this course.")

        if len(course.enrolled_students) >= course.capacity:
            raise EnrollmentError("Course is full.")


        course.enrolled_students.append(student.user_id)
        if course_code not in student.enrolled_courses:
            student.enrolled_courses.append(course_code)

        self.save()    

    def drop_student_from_course(self, student: Student, course_code: str):
        course_code = course_code.upper()
        if course_code not in self.courses:
            raise EnrollmentError("Course not found.")

        course = self.courses[course_code]

        if student.user_id not in course.enrolled_students:
            raise EnrollmentError("You are not enrolled in this course.")

        course.enrolled_students.remove(student.user_id)
        if course_code in student.enrolled_courses:
            student.enrolled_courses.remove(course_code)


        self.save()


# ===========================
#       HELPER MENUS
# ===========================


def function_main_menu(system: UniversitySystem):
    """Main menu loop."""
    while True:
        print("\n=== UniPortal ===")
        print("1. Register as Student")
        print("2. Log in as Student")
        print("3. Register as Professor")
        print("4. Log in as Professor")
        print("5. List all courses")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_student_registration(system)
        elif choice == "2":
            handle_student_login(system)
        elif choice == "3":
            handle_professor_registration(system)
        elif choice == "4":
            handle_professor_login(system)
        elif choice == "5":
            handle_list_courses(system)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def function_stu_menu(system: UniversitySystem, student: Student):
    """Student menu."""
    while True:
        print(f"\n=== Student Menu ({student.name}, {student.user_id}) ===")
        print("1. View all available courses")
        print("2. View my courses")
        print("3. Enroll in a course")
        print("4. Drop a course")
        print("5. View my grades")
        print("0. Log out")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_student_view_all_courses(system, student)
        elif choice == "2":
            handle_student_view_my_courses(system, student)
        elif choice == "3":
            handle_student_enroll(system, student)
        elif choice == "4":
            handle_student_drop(system, student)
        elif choice == "5":
            handle_student_view_grades(system, student)
        elif choice == "0":
            print("Logging out from student account...")
            break
        else:
            print("Invalid choice. Please try again.")



def handle_student_view_all_courses(system: UniversitySystem, student: Student):
    print("\n--- All Available Courses ---")    
    courses = system.list_courses()
    if not courses:
         print("No courses available yet.")
         return
    
    status_parts = []

    for course in courses:
        if course.course_code in student.enrolled_courses:
            status_parts.append('Enrolled')
        if len(course.enrolled_students) > course.capacity:
            status_parts.append('Full')            
        status = " | ".join(status_parts) if status_parts else "OPEN"

        print(f"[{course.course_code}] {course.title}")
        print(f"  Professor ID: {course.professor_id}")
        print(f"  Capacity: {course.capacity} (Enrolled: {len(course.enrolled_students)})")
        print(f"  Schedule: {course.schedule}")
        print(f"  Status: {status}")

def handle_student_view_my_courses(system: UniversitySystem, student: Student):
    print("\n--- My Courses ---")
    if not student.enrolled_courses:
        print("You are not enrolled in any courses yet.")
        return
    for code in student.enrolled_courses:
        course = system.courses.get(code)
        if course:
            print(f"[{course.course_code}] {course.title}")
            print(f"  Schedule: {course.schedule}")
            print(f"  Professor ID: {course.professor_id}")
        else:
            print(f"[{code}] (course not found in system)")      

def handle_student_enroll(system: UniversitySystem, student: Student):
    print("\n--- Enroll in a Course ---")
    course_code = input("Enter course code to enroll (e.g. CS101): ").strip().upper()
    try:
        system.enroll_student_in_course(student, course_code)
        print(f"[OK] You have been enrolled in {course_code}.")
    except EnrollmentError as e:
        print(f"[ERROR] {e}")
    except ValidationError as e:
        print(f"[ERROR] {e}")
  
def handle_student_drop(system: UniversitySystem, student: Student):
    print("\n--- Drop a Course ---")
    if not student.enrolled_courses:
        print("You are not enrolled in any courses.")
        return

    print("Your current courses:")
    for code in student.enrolled_courses:
        print(f" - {code}")

    course_code = input("Enter course code to drop (e.g. CS101): ").strip().upper()
    try:
        system.drop_student_from_course(student, course_code)
        print(f"[OK] You have dropped {course_code}.")
    except EnrollmentError as e:
        print(f"[ERROR] {e}")

def handle_student_view_grades(system: UniversitySystem, student: Student):
    print("\n--- My Grades ---")
    if not student.grades:
        print("No grades have been assigned yet.")
        return

    for code, grade in student.grades.items():
        title = system.courses.get(code).title if code in system.courses else "(unknown course)"
        print(f"{code} - {title}: {grade}")    

def function_prof_menu(system: UniversitySystem, professor: Professor):
    """Professor menu."""
    while True:
        print(f"\n=== Professor Menu ({professor.name}, {professor.user_id}) ===")
        print("1. View my courses")
        print("2. Create a new course")
        print("3. Assign grades")
        print("0. Log out")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_prof_view_courses(system, professor)
        elif choice == "2":
            handle_prof_add_course(system, professor)
        elif choice == "3":
            handle_prof_assign_grades(system, professor)
        elif choice == "0":
            print("Logging out from professor account...")
            break
        else:
            print("Invalid choice. Please try again.")

# ===========================
#     MENU HANDLER HELPERS
# ===========================


def handle_prof_assign_grades(system: UniversitySystem, professor: Professor):
    print("\n--- Assign Grades ---")

    if not professor.courses_teaching:
        print("You are not teaching any courses yet.")
        return
    print("Your courses:")
    for code in professor.courses_teaching:
        course = system.courses.get(code)  
        if course:
            print(f" - {course.course_code}: {course.title}")
        else:
            print(f" - {code} (not found in system)")                  
    course_code = input("Enter course code to grade (e.g. CS101): ").strip().upper()
    
    if course_code not in system.courses:
        print("[ERROR] Course not found.")
        return
    
    course = system.courses[course_code]

    if course.professor_id != professor.user_id:
        print("[ERROR] You are not assigned to this course.")
        return   
     
    if not course.enrolled_students:
        print("No students enrolled in this course yet.")
        return
    
    print(f"\nStudents enrolled in {course_code} - {course.title}:")

    for sid in course.enrolled_students:
        student = system.students.get(sid)
        if student:
            current_grade = student.grades.get(course_code, "N/A")
            print(f" - {sid} | {student.name} | Current grade: {current_grade}")
        else:
            print(f" - {sid} | (student not found in system)")        
    
    student_id = input("Enter student ID to grade (e.g. S1001): ").strip()
    if not student_id:
        print("No student ID entered. Cancelling.")
        return

    grade = input("Enter grade (A, A-, B+, B, B-, C+, C, C-, D, F): ").strip()
    try:
        system.assign_grade(professor, course_code, student_id, grade)
        print(f"[OK] Grade {grade.upper()} assigned to student {student_id} in {course_code}.")
    except (ValidationError, EnrollmentError, AuthenticationError) as e:
        print(f"[ERROR] {e}")


def handle_student_registration(system: UniversitySystem):
    print("\n--- Student Registration ---")
    try:
        name = input("Full name: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        major = input("Major: ").strip()
        year_str = input("Year (1-4): ").strip()
        year = int(year_str)

        student = system.register_student(name, email, password, major, year)
        print(f"[OK] Student registered with ID: {student.user_id}")
    except (ValidationError, ValueError) as e:
        print(f"[ERROR] {e}")


def handle_student_login(system: UniversitySystem):
    print("\n--- Student Login ---")
    email = input("Email: ").strip()
    password = input("Password: ").strip()
    try:
        student = system.authenticate_student(email, password)
        print("[OK] Login successful.")
        function_stu_menu(system, student)
    except AuthenticationError as e:
        print(f"[ERROR] {e}")


def handle_professor_registration(system: UniversitySystem):
    print("\n--- Professor Registration ---")
    try:
        name = input("Full name: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        department = input("Department: ").strip()

        professor = system.register_professor(name, email, password, department)
        print(f"[OK] Professor registered with ID: {professor.user_id}")
    except ValidationError as e:
        print(f"[ERROR] {e}")


def handle_professor_login(system: UniversitySystem):
    print("\n--- Professor Login ---")
    email = input("Email: ").strip()
    password = input("Password: ").strip()
    try:
        professor = system.authenticate_professor(email, password)
        print("[OK] Login successful.")
        function_prof_menu(system, professor)
    except AuthenticationError as e:
        print(f"[ERROR] {e}")



def handle_prof_view_courses(system: UniversitySystem, professor: Professor):
    print("\n--- My Courses ---")
    if not professor.courses_teaching:
        print("You are not teaching any courses yet.")
        return

    for code in professor.courses_teaching:
        course = system.courses.get(code)
        if course:
            print(f"[{course.course_code}] {course.title} | "
                  f"Capacity: {course.capacity} | "
                  f"Enrolled: {len(course.enrolled_students)} | "
                  f"Schedule: {course.schedule}")
        else:
            # Shouldn't normally happen, but just in case
            print(f"[{code}] (course not found in system)")


def handle_prof_add_course(system: UniversitySystem, professor: Professor):
    print("\n--- Create a New Course ---")
    try:
        course_code = input("Course code (e.g. CS101): ").strip().upper()
        title = input("Course title: ").strip()
        capacity_str = input("Capacity (number of students): ").strip()
        schedule = input("Schedule (e.g. Mon,Wed 10:00-11:30): ").strip()

        capacity = int(capacity_str)
        if capacity <= 0:
            raise ValidationError("Capacity must be a positive integer.")

        course = system.add_course(
            course_code=course_code,
            title=title,
            professor_id=professor.user_id,
            capacity=capacity,
            schedule=schedule,
        )

        print(f"[OK] Course created: [{course.course_code}] {course.title}")
    except (ValidationError, ValueError) as e:
        print(f"[ERROR] {e}")

def handle_list_courses(system: UniversitySystem):
    print("\n--- All Courses ---")
    courses = system.list_courses()
    if not courses:
        print("No courses available yet.")
        return
    for course in courses:
        print(f"[{course.course_code}] {course.title} | "
              f"Professor ID: {course.professor_id} | "
              f"Capacity: {course.capacity} | "
              f"Schedule: {course.schedule}")
        



# ===========================
#           MAIN
# ===========================

def main():
    system = UniversitySystem()
    function_main_menu(system)


if __name__ == "__main__":
    main()