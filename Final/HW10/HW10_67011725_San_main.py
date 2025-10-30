import ZODB, ZODB.FileStorage
from HW10_67011725_San_models import *

storage = ZODB.FileStorage.FileStorage('mydata.fs')
db = ZODB.DB(storage)
connection = db.open()
root = connection.root()

if __name__ == "__main__":
    courses = root["courses"]

    for c in courses:
        course: Course = courses[c]
        course.printDetail()
    print()

    students = root["students"]
    for s in students:
        student = students[s]
        student.printTranscript()
        print()

    connection.close()
    db.close()
