def main():
    print("=" * 50)
    print("SEN 401 Lab 1: SCM Setup & Baseline Creation")
    print("Student: Babatunde Salimon - 30074480")
    print("=" * 50)
    
    students = get_students()
    print(f"\nLoaded {len(students)} students:")
    for s in students:
        print(f" - {s['name']}: {s['score']}")
    
    avg = calculate_average(students)
    highest = find_highest_score(students)
    lowest = find_lowest_score(students)
    
    print("-" * 50)
    print(f"Average Score: {avg}")
    print(f"Highest: {highest['name']} - {highest['score']}")
    print(f"Lowest: {lowest['name']} - {lowest['score']}")
    print("=" * 50)

if _name_ == "_main_":
    main()