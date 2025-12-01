class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        total = 0
        count = 0
        for course in self.grades:
            grades_list = self.grades[course]
            for grade in grades_list:
                total += grade
                count += 1
        if count == 0:
            return 0
        return total / count

    def __str__(self):
        avg = self.average_grade()
        return "Имя: {}\nФамилия: {}\nСредняя оценка за лекции: {:.1f}".format(
            self.name, self.surname, avg)

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return False
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return False
        return self.average_grade() <= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return False
        return self.average_grade() == other.average_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            print("Ошибка")

    def __str__(self):
        return "Имя: {}\nФамилия: {}".format(self.name, self.surname)

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}

    def average_grade(self):
        total = 0
        count = 0
        for course in self.grades:
            grades_list = self.grades[course]
            for grade in grades_list:
                total += grade
                count += 1
        if count == 0:
            return 0
        return total / count

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            print("Ошибка")
            return
        if course not in self.courses_in_progress:
            print("Ошибка")
            return
        if course not in lecturer.courses_attached:
            print("Ошибка")
            return
        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]

    def __str__(self):
        avg = self.average_grade()
        courses_in_progress = ", ".join(self.courses_in_progress)
        finished_courses = ", ".join(self.finished_courses)
        return ("Имя: {}\nФамилия: {}\nСредняя оценка за домашние задания: {:.1f}\n"
                "Курсы в процессе изучения: {}\nЗавершенные курсы: {}").format(
                    self.name, self.surname, avg, courses_in_progress, finished_courses)

    def __lt__(self, other):
        if not isinstance(other, Student):
            return False
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return False
        return self.average_grade() <= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return self.average_grade() == other.average_grade()


lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')


lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Python']


lecturer1.grades = {'Python': [5, 4]}

lecturer2.grades = {'Python': [3, 4, 5]}


reviewer = Reviewer('Ольга', 'Смирнова')
reviewer.courses_attached += ['Python']


student1 = Student('Анна', 'Сидорова', 'Ж')
student2 = Student('Михаил', 'Кузнецов', 'М')


student1.courses_in_progress += ['Python']
student2.courses_in_progress += ['Python']

student1.finished_courses += ['Основы программирования']
student2.finished_courses += ['Основы программирования']


student1.grades = {'Python': [5, 5]}
student2.grades = {'Python': [2, 4]}


print(lecturer1)
print(lecturer2)
print(reviewer)
print(student1)
print(student2)


print("lecturer1 > lecturer2?", lecturer1 > lecturer2)  # True
print("student1 < student2?", student1 < student2)      # False
print("student1 == student2?", student1 == student2)    # False

