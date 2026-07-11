def calculate_average(students):
    """Calculate average score. WARNING: crashes if list empty."""
    total = sum(s["score"] for s in students)
    return total / len(students)

def find_highest_score(students):
    """Return student dict with highest score."""
    return max(students, key=lambda s: s["score"])

def find_lowest_score(students):
    """Return student dict with lowest score."""
    return min(students, key=lambda s: s["score"])