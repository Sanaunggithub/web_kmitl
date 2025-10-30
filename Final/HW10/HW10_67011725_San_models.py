import persistent

class Course(persistent.Persistent):
    def __init__(self, id, name, credit) -> None:
        super().__init__()
        self._credit = credit
        self._id: int = id
        self._name: str = name
        self._gradeScheme = [
            {"Grade": "A", "min": 80, "max": 100},
            {"Grade": "B", "min": 70, "max": 79},
            {"Grade": "C", "min": 60, "max": 69},
            {"Grade": "D", "min": 50, "max": 59},
            {"Grade": "F", "min": 0, "max": 49}
        ]
    
    def getCredit(self):
        return self._credit
    
    def setName(self, name):
        self._name = name

    def printDetail(self):
        print(f"ID: {self._id} Course: {self._name}, Credit {self.getCredit()}")

    def scoreGrading(self, score):
        for g in self._gradeScheme:
            if g["min"] <= score <= g["max"]:
                return g["Grade"]
        return "N/A"
    
    def setGradeScheme(self, scheme):
        if all(("Grade" in s and "min" in s and "max" in s) for s in scheme):
            self._gradeScheme = scheme
        else:
            print("Invalid grade scheme format!")


class Student(persistent.Persistent):
    def __init__(self, id, name) -> None:
        super().__init__()
        self._enrolls: list[Enrollment] = []
        self._id: int = id
        self._name: str = name

    def enrollCourse(self, course, score):
        new_enrollment = Enrollment(course, self, score)
        self._enrolls.append(new_enrollment)
        return new_enrollment 
    
    def getEnrollment(self, course):
        for enroll in self._enrolls:
            if enroll.getCourse() == course:
                return enroll
        return None

    def printTranscript(self):
        creditXgrade = 0.0
        total_credits = 0

        print(f"ID: {self._id} Name: {self._name}")
        print("Course List")

        for enroll in self._enrolls:
            course = enroll.getCourse()
            score = enroll.getScore()
            grade = enroll.getGrade()
            credit = course.getCredit()

            creditXgrade += credit * self._gradePoint(grade)
            total_credits += credit

            print(f"   ID: {course._id} Course: {course._name}, Credit {credit} Score: {score} Grade: {grade}")

        gpa = creditXgrade / total_credits if total_credits > 0 else 0
        print(f"Total GPA is: {round(gpa,2)}")

    def _gradePoint(self, grade):
        return {"A":4, "B":3, "C":2, "D":1, "F":0}.get(grade,0)
    
    def setName(self, name):
        self._name = name


class Enrollment(persistent.Persistent):
    def __init__(self, course: Course, student: Student, score: int) -> None:
        super().__init__()
        self._course = course
        self._student = student
        self._score = score

    def getCourse(self):
        return self._course
    
    def getScore(self):
        return self._score
    
    def getGrade(self):
        return self._course.scoreGrading(self._score)
    
    def printDetail(self):
        self._course.printDetail()
        print(f"Score: {self._score} Grade: {self.getGrade()}")

    def setScore(self, score):
        self._score = score
