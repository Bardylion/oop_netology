from functools import total_ordering

@total_ordering
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'
    
    def __str__(self):
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        finished_courses_str = ", ".join(self.finished_courses)
        
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.get_student_average():.1f}\n'
                f'Курсы в процессе изучения: {courses_in_progress_str}\n'
                f'Завершенные курсы: {finished_courses_str}')
    
    def get_student_average(self):
        if not self.grades:
            return 0
        
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        
        return sum(all_grades) / len(all_grades)
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            print("Ошибка: можно сравнивать только студентов")
            return NotImplemented
        return self.get_student_average() < other.get_student_average()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            print("Ошибка: можно сравнивать только студентов")
            return NotImplemented
        return self.get_student_average() == other.get_student_average()
    
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

@total_ordering
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_lecturer_average(self):
        if not self.grades:
            return 0
        
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.get_lecturer_average():.1f}')
    
    def __lt__(self, other):
        """Оператор < (меньше) - достаточно определить его и __eq__"""
        if not isinstance(other, Lecturer):
            print("Ошибка: можно сравнивать только лекторов")
            return NotImplemented
        return self.get_lecturer_average() < other.get_lecturer_average()
    
    def __eq__(self, other):
        """Оператор == (равно)"""
        if not isinstance(other, Lecturer):
            print("Ошибка: можно сравнивать только лекторов")
            return NotImplemented
        return self.get_lecturer_average() == other.get_lecturer_average()
    

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
        
    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}')

def average_student_grade(students_list, course_name):

    all_grades = []  # список для всех оценок по курсу
    
    for student in students_list:
        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])
    
    if all_grades:
        average = sum(all_grades) / len(all_grades)
        return round(average, 2)
    else:
        return 0
    

def average_lecturer_grade(lecturers_list, course_name):

    all_grades = []
    
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])
    
    if all_grades:
        average = sum(all_grades) / len(all_grades)
        return round(average, 2)
    else:
        return 0
reviewer1 = Reviewer("Анна", "Сидорова")
reviewer2 = Reviewer("Максим", "Козлов")
lecturer1 = Lecturer("Иван", "Иванов")
lecturer2 = Lecturer("Елена", "Петрова")
student1 = Student("Ольга", "Алёхина", "Ж")
student2 = Student("Дмитрий", "Соколов", "М")

# Назначаем курсы проверяющим (какие курсы они могут проверять)
reviewer1.courses_attached = ["Python", "Java"]
reviewer2.courses_attached = ["Python", "Git"]

# Назначаем курсы лекторам (какие курсы они ведут)
lecturer1.courses_attached = ["Python", "C++"]
lecturer2.courses_attached = ["Python", "Java"]

# Назначаем студентам курсы, которые они изучают
student1.courses_in_progress = ["Python", "Java"]
student2.courses_in_progress = ["Python", "Git"]

# Назначаем студентам завершённые курсы
student1.finished_courses = ["Введение в программирование"]
student2.finished_courses = ["Алгоритмы и структуры данных"]

# Ревьюер1 оценивает студентов
reviewer1.rate_hw(student1, "Python", 9)
reviewer1.rate_hw(student1, "Python", 10)
reviewer1.rate_hw(student1, "Java", 8)
reviewer1.rate_hw(student2, "Python", 7)

# Ревьюер2 оценивает студентов
reviewer2.rate_hw(student2, "Git", 9)
reviewer2.rate_hw(student2, "Git", 10)
reviewer2.rate_hw(student1, "Python", 8)

# Студент1 оценивает лекторов
student1.rate_lecturer(lecturer1, "Python", 10)
student1.rate_lecturer(lecturer1, "Python", 9)
student1.rate_lecturer(lecturer2, "Java", 8)
student1.rate_lecturer(lecturer2, "Java", 9)

# Студент2 оценивает лекторов
student2.rate_lecturer(lecturer1, "Python", 8)
student2.rate_lecturer(lecturer1, "Python", 9)
student2.rate_lecturer(lecturer2, "Python", 10)

# вывод __str__
print("=" * 50)
print("ПРОВЕРЯЮЩИЕ:")
print("=" * 50)
print(reviewer1)
print()
print(reviewer2)

print("\n" + "=" * 50)
print("ЛЕКТОРЫ:")
print("=" * 50)
print(lecturer1)
print()
print(lecturer2)

print("\n" + "=" * 50)
print("СТУДЕНТЫ:")
print("=" * 50)
print(student1)
print()
print(student2)

# методы сравнения
print("\n" + "=" * 50)
print("СРАВНЕНИЕ ЛЕКТОРОВ:")
print("=" * 50)
if lecturer1 > lecturer2:
    print(f"{lecturer1.name} {lecturer1.surname} > {lecturer2.name} {lecturer2.surname}")
elif lecturer1 < lecturer2:
    print(f"{lecturer1.name} {lecturer1.surname} < {lecturer2.name} {lecturer2.surname}")
else:
    print(f"{lecturer1.name} {lecturer1.surname} = {lecturer2.name} {lecturer2.surname}")

print(f"\nСредняя оценка {lecturer1.name}: {lecturer1.get_lecturer_average():.1f}")
print(f"Средняя оценка {lecturer2.name}: {lecturer2.get_lecturer_average():.1f}")

print("\n" + "=" * 50)
print("СРАВНЕНИЕ СТУДЕНТОВ:")
print("=" * 50)
if student1 > student2:
    print(f"{student1.name} {student1.surname} > {student2.name} {student2.surname}")
elif student1 < student2:
    print(f"{student1.name} {student1.surname} < {student2.name} {student2.surname}")
else:
    print(f"{student1.name} {student1.surname} = {student2.name} {student2.surname}")

print(f"\nСредняя оценка {student1.name}: {student1.get_student_average():.1f}")
print(f"Средняя оценка {student2.name}: {student2.get_student_average():.1f}")

print("\n" + "=" * 50)
print("СТАТИСТИКА ПО КУРСАМ:")
print("=" * 50)

# средние оценки лекторов и студентов
# Список всех студентов
all_students = [student1, student2]

# Список всех лекторов
all_lecturers = [lecturer1, lecturer2]

# Курсы для проверки
courses_to_check = ["Python", "Java", "Git", "C++"]

for course in courses_to_check:
    print(f"\n--- Курс: {course} ---")
    
    # Средняя оценка студентов
    avg_students = average_student_grade(all_students, course)
    print(f"Средняя оценка студентов за ДЗ: {avg_students}")
    
    # Средняя оценка лекторов
    avg_lecturers = average_lecturer_grade(all_lecturers, course)
    print(f"Средняя оценка лекторов: {avg_lecturers}")