import statistics

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, name: str, score: float):
        self.students.append({"name": name, "score": score})
        return {"message": "Student added"}
    def get_all_students(self):
        return self.students

    def get_average(self):
        if not self.students:
            return 0
        scores = [s["score"] for s in self.students]
        return sum(scores) / len(scores)

    def get_median(self):
        if not self.students:
            return 0
        scores = [s["score"] for s in self.students]
        return statistics.median(scores)  # <-- this needs the import above