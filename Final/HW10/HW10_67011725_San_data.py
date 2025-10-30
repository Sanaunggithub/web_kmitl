import ZODB, ZODB.FileStorage
import transaction
from HW10_67011725_San_models import *
from BTrees._OOBTree import OOBTree

storage = ZODB.FileStorage.FileStorage('mydata.fs')
db = ZODB.DB(storage)
connection = db.open()
root = connection.root()

if __name__ == "__main__":
    if "courses" not in root:
        root["courses"] = OOBTree()

    if "students" not in root:   
        root["students"] = OOBTree()

    if "enrollments" not in root:
        root["enrollments"] = OOBTree()

    course1 = Course(101, "Computer Programming", 4)
    course2 = Course(201, "Web Programming", 4)
    course3 = Course(202, "Software Engineering Principle", 5)
    course4 = Course(301, "Artificial Intelligent", 3)

    root["courses"][101] = course1
    root["courses"][201] = course2
    root["courses"][202] = course3
    root["courses"][301] = course4

    student1 = Student(1100, "Mr. SAN")
    student1.enrollCourse(course1, 75)  
    student1.enrollCourse(course2, 81)  
    student1.enrollCourse(course3, 81)  
    student1.enrollCourse(course4, 57)  

    root["students"][1100] = student1

    transaction.commit()
    connection.close()
    db.close()
