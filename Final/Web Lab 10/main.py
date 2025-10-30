from persistent import Persistent
import ZODB, ZODB.FileStorage
import persistent
import BTrees.OOBTree
import transaction

storage = ZODB.FileStorage.FileStorage("data.fs")
db = ZODB.DB(storage)
connection = db.open()
root = connection.root

class Course (Persistent):
    def __init__(self, course_id: int, name: str, credit: int):
        self.id = course_id
        self.name = name
        self.credit = credit

    def getCredit(self):
        return self.credit
    
    def setName(self, name:str):
        self.name = name

    def printDetail(self):
        print(f"Course ID: {self.id} Name: {self.name} Credit: {self.credit}")

class Student (Persistent):
    def __init__(self, id:int, name: str):
        self.enrolls = []
        self.id = id
        self.name = name

    def enrollCourse(self, course: Course):
        enrollment = Enrollment(self, course)
        self.enrolls.append(enrollment)
        return enrollment
    
    def getEnrollment(self, course: Course):
        for e in self.enrolls:
            if e.course == course:
                return e
        return None
    
    def printTranscript(self):
        print(f"Transcript for {self.name} (ID: {self.id})")
        total_points = 0
        total_credits = 0
        grade_map = {
            "A" : 4.0,
            "B+" : 3.5,
            "B" : 3.0,
            "C+" : 2.5,
            "C" : 2.0,
            "D+" : 1.5,
            "D" : 1.0,
            "F" : 0.0
        }

        gpa = 0.0

        for e in self.enrolls:
            e.printDetail()
            if e.grade in grade_map:
                total_points += grade_map[e.grade] * e.course.credit
                total_credits += e.course.credit
            if total_credits > 0:
                gpa = total_points / total_credits
            else:
                print("No Courses Enrolled.")
        print(f"Total GPA : {gpa: .2f}")
        


    def setName(self, name: str):
        self.name = name

class Enrollment (Persistent):
    def __init__(self, student, course, grade: str = None):
        self.student = student
        self.course = course
        self.grade =  grade

    def getCourse(self):
        return self.couse
    
    def getGrade(self):
        return self.grade
    
    def printDetail(self):
        print(f"ID: {self.course.id} Course: {self.course.name} Grade: {self.grade}")

    def setGrade(self, grade: str):
        self.grade = grade


root.courses = BTrees.OOBTree.BTree()
root.courses[101] = Course(101, "Computer Programming", 4)
root.courses[201] = Course(201, "Web Programming", 4)
root.courses[202] = Course(202, "Software Engineering Principle", 5)
root.courses[301] = Course(301, "Artificial Intelligent", 3)
    
def retrive_course(course_id):
    return root.courses(course_id)

c = root.courses[101]
c.setName("Computer Programming")
c = root.courses[201]
c.setName("Web Programming")
c = root.courses[202]
c.setName("Software Engineering Principle")
c = root.courses[301]
c.setName("Artificial Intelligent")

root.students = BTrees.OOBTree.BTree()
root.students[1101] = Student(1101, "Mr. Person 1")
root.students[1102] = Student(1101, "Mr. Person 2")
root.students[1103] = Student(1101, "Mr. Person 3")
s = root.students[1101]
s.setName("Mr. Person 1")
s = root.students[1102]
s.setName("Mr. Person 2")
s = root.students[1103]
s.setName("Mr. Person 3")

person1 = root.students[1101]
course1 = root.courses[101]
course2 = root.courses[201]
course3 = root.courses[301]
enrollment1 = person1.enrollCourse(course1)
enrollment2 = person1.enrollCourse(course2)
enrollment3 = person1.enrollCourse(course3)
enrollment1.grade = "B"
enrollment2.grade = "B"
enrollment3.grade = "C"

person2 = root.students[1102]
course1 = root.courses[101]
course2 = root.courses[201]
course3 = root.courses[202]
enrollment1 = person2.enrollCourse(course1)
enrollment2 = person2.enrollCourse(course2)
enrollment3 = person2.enrollCourse(course3)
enrollment1.grade = "A"
enrollment2.grade = "B"
enrollment3.grade = "D"

person3 = root.students[1103]
course1 = root.courses[101]
course2 = root.courses[201]
course3 = root.courses[202]
course4 = root.courses[301]
enrollment1 = person3.enrollCourse(course1)
enrollment2 = person3.enrollCourse(course2)
enrollment3 = person3.enrollCourse(course3)
enrollment4 = person3.enrollCourse(course4)
enrollment1.grade = "C"
enrollment2.grade = "A"
enrollment3.grade = "B"
enrollment4.grade = "C"


transaction.commit()

db.close()
connection.close()