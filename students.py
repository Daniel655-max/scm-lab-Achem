def average_score(data):
    if len(data) == 0:  # Fix for empty list
        return 0
    total = 0
    for _, score in data:
        total += score
    return total / len(data)

def add_student(students, name, score):
    students.append((name, score))  # Fix: removed quotes

students = []
print("Current students:", students)
print("Average score:", average_score(students))
def add_student(students, name, score):
    if not isinstance(name, str) or not isinstance(score, (int, float)):
        print("Invalid input")
        return
    students.append((name, score))
    import statistics
print(f"Median score: {statistics.median([s for _, s in students])}")
def average_score(data):
    """Calculate average score. Returns 0 if list is empty."""
    if len(data) == 0:
        return 0
    total = sum(score for _, score in data)
    return total / len(data)