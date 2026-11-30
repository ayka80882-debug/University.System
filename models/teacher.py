from person import Person


class Teacher(Person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)
        self.teacherID = teacherID
        self.__salary = 0
        self.salary = salary  
        self.courses = []

        Teacher.teacherCount += 1

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value >= 0:
            self.__salary = value
        else:
            print("Salary menfi ola bilmez")

    def addCourse(self, course):
        if course not in self.courses:
            self.courses.append(course)
        else:
            print("Bu fenn elave olunub!")

    

    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount