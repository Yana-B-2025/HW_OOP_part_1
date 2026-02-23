# 1.  Перегрузите магический метод __str__ у всех классов.
# У проверяющих он должен выводить информацию в следующем виде:
# print(some_reviewer)
# Имя: Some
# Фамилия: Buddy
# У лекторов:

# print(some_lecturer)
# Имя: Some
# Фамилия: Buddy
# Средняя оценка за лекции: 9.9
# А у студентов так:

# print(some_student)
# Имя: Ruoy
# Фамилия: Eman
# Средняя оценка за домашние задания: 9.9
# Курсы в процессе изучения: Python, Git
# Завершенные курсы: Введение в программирование

# 2. Реализуйте возможность сравнивать (через операторы сравнения) 
# между собой лекторов по средней оценке за лекции и студентов 
# по средней оценке за домашние задания.
# Реализовано сравнение (>, <, ==) лекторов и студентов 
# по средней оценке.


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
    
    # Сравниваем по цене >
    def __lt__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return NotImplemented
        return self.avg_grade() > other.avg_grade()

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
    
    # Сравниваем по цене >
    def __lt__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return NotImplemented
        return self.avg_grade() > other.avg_grade()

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

        

some_student = Student('Ruoy', 'Eman')
some_lecturer = Lecturer('Some', 'Buddy')
some_revier = Reviewer ('Some', 'Buddy')
some_student.grades = {
    'Python': [10, 10, 9, 10],
    'Git': [10, 10],
    'Введение в программирование': [10]
}

some_lecturer.grades = {
    'Python': [10, 10, 9, 10],
    'Git': [10, 10, 10]
}

some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses = ["Введение в программирование"]


print(some_revier)
print(some_lecturer)
print(some_student)
print(some_student > some_lecturer)
print(some_student < some_lecturer)
print(some_student == some_lecturer)
