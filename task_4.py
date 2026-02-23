# Создайте по 2 экземпляра каждого класса, вызовите все созданные методы, 
# а также реализуйте две функции:
# для подсчета средней оценки за домашние задания по всем студентам 
# в рамках конкретного курса (в качестве аргументов принимаем список студентов 
# и название курса);
# для подсчета средней оценки за лекции всех лекторов в рамках курса (в качестве 
# аргумента принимаем список лекторов и название курса).


class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'
        
    def avg_grade(self):
        all_grades = []
        for course_grades in self.grades.values():  
            for grade in course_grades:            
                all_grades.append(grade)  
        if all_grades:
            return sum(all_grades) / len(all_grades)
        return 0
    
    def __str__(self):
        courses_in_p = ", ".join(self.courses_in_progress)
        finished_c = ", ".join(self.finished_courses)
    
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self.avg_grade():.1f}\n"
                f"Курсы в процессе изучения: {courses_in_p}\n"
                f"Завершенные курсы: {finished_c}\n")
    
    # Сравниваем по цене <
    def __lt__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return NotImplemented
        return self.avg_grade() < other.avg_grade()   


    # Проверяем на равенство ==
    def __eq__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return NotImplemented
        return self.avg_grade() == other.avg_grade()     
    

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname


class Lecturer(Mentor):
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.grades = {}
        all_grades_lecturer = []

    def avg_grade(self):
        all_grades = []
        for course_grades in self.grades.values():  
            for grade in course_grades:            
                all_grades.append(grade)  
        if all_grades:
            return sum(all_grades) / len(all_grades)
        return 0
    
    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка: {self.avg_grade():.1f}\n")
    
    # Сравниваем по цене <
    def __lt__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return NotImplemented
        return self.avg_grade() < other.avg_grade()
 

    # Проверяем на равенство ==
    def __eq__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return NotImplemented
        return self.avg_grade() == other.avg_grade()
        

class Reviewer(Mentor):
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
        
    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n")

        

student_1 = Student('Иван', 'Иванов')
student_2 = Student('Петр', 'Петров')
lecturer_1 = Lecturer('Алексанр', 'Александров')
lecturer_2 = Lecturer('Сергей', 'Сергеев')
revier_1 = Reviewer ('Анна', 'Иванова')
revier_2 = Reviewer ('Мария', 'Петрова')

student_1.grades = {
    'Python': [10, 10, 9, 10],
    'Git': [10, 10],
    'Введение в программирование': [10]
}

student_2.grades = {
    'Python': [10, 9, 10],
    'Git': [10, 10],
    'Введение в программирование': [10,8]
}

lecturer_1.grades = {
    'Python': [10, 10, 9, 10],
    'Git': [10, 10, 10]
}

lecturer_2.grades = {
    'Python': [8, 10, 9, 10],
    'Git': [10, 8, 10, 7]
}

student_1.courses_in_progress += ['Python', 'Git']
student_1.finished_courses = ["Введение в программирование"]
student_1.courses_attached = ['Python', 'Git', 'Введение в программирование']

student_2.courses_in_progress += ['Python', 'Введение в программирование']
student_2.finished_courses = ["Git"]
student_2.courses_attached = ['Python', 'Git', 'Введение в программирование']

lecturer_1.courses_attached = ['Python', 'Git', 'Введение в программирование']
lecturer_2.courses_attached = ['Python', 'Git', 'Введение в программирование']



print(student_1)
print(student_2)
print(lecturer_1)
print(lecturer_2)
print(revier_1)
print(revier_2)

print(student_1 > lecturer_1)
print(student_2 > lecturer_2)
print(student_1 < lecturer_1)
print(student_2 < lecturer_2)
print(student_1 == lecturer_1)
print(student_2 == lecturer_2)
print()

students_list = [student_1, student_2]
lecturers_list = [lecturer_1, lecturer_2]

def avg_grade_students(student_list, course_name):
    all_grades = []
    for student in student_list:
        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])
    
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


def avg_grade_lecturers(lecturer_list, course_name):
    all_grades = []
    for lecturer in lecturer_list:
        if course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])
            
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

python_avg_students = avg_grade_students(students_list, 'Python')
print(f"Средняя оценка студентов по курсу Python: {python_avg_students:.2f}")

git_avg_students = avg_grade_students(students_list, 'Git')
print(f"Средняя оценка студентов по курсу Git: {git_avg_students:.2f}")

program_avg_students = avg_grade_students(students_list, 'Введение в программирование')
print(f"Средняя оценка студентов по курсу Введение в программирование: {program_avg_students:.2f}\n")


python_avg_lecturers = avg_grade_lecturers(lecturers_list, 'Python')
print(f"Средняя оценка лекторов по курсу Python: {python_avg_lecturers:.2f}")

git_avg_lecturers = avg_grade_lecturers(lecturers_list, 'Git')
print(f"Средняя оценка лекторов по курсу Git: {git_avg_lecturers:.2f}")

program_avg_lecturers = avg_grade_students(lecturers_list, 'Введение в программирование')
print(f"Средняя оценка студентов по курсу Введение в программирование: {program_avg_lecturers:.2f}\n")