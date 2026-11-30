from dataclasses import dataclass , field


@dataclass
class Course:
    courseID: str
    title : str
    teacher : object
    students : list = field(default_factory=list)


    def addCourse(self , student):
        if student not in self.students:
            self.students.append(student)

    def removeStudent(self , student):
        if student not in self.students:
            print("Telebe yoxdur")
        else:
            self.students.remove(student)

    def __len__(self):
        return len(self.students)