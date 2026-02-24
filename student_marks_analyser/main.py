class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0

    def total(self):
        return sum(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 90: return 'A'
        elif avg >= 80: return 'B'
        elif avg >= 70: return 'C'
        elif avg >= 60: return 'D'
        else: return 'F'


class MarksAnalyzer:
    def __init__(self):
        self.students = []

    def add_student(self, name, marks):
        student = Student(name, marks)
        self.students.append(student)

    def get_topper(self):
        return max(self.students, key=lambda s: s.average())

    def get_class_average(self):
        return sum(s.average() for s in self.students) / len(self.students)

    def sort_by_average(self):
        return sorted(self.students, key=lambda s: s.average(), reverse=True)

    def display_all(self):
        print(f"{'Name':<15} {'Marks':<20} {'Total':<8} {'Average':<10} {'Grade':<6}")
        print("-" * 60)
        for s in self.students:
            print(f"{s.name:<15} {str(s.marks):<20} {s.total():<8} {s.average():<10.2f} {s.grade():<6}")


def main():
    analyzer = MarksAnalyzer()
    
    while True:
        print("\n--- Student Marks Analyser ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Show Topper")
        print("4. Class Average")
        print("5. Sort by Average")
        print("6. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            name = input("Enter student name: ")
            marks = list(map(float, input("Enter marks (space-separated): ").split()))
            analyzer.add_student(name, marks)
            print("Student added successfully!")
        elif choice == '2':
            analyzer.display_all()
        elif choice == '3':
            topper = analyzer.get_topper()
            print(f"Topper: {topper.name} with average {topper.average():.2f}")
        elif choice == '4':
            print(f"Class Average: {analyzer.get_class_average():.2f}")
        elif choice == '5':
            sorted_students = analyzer.sort_by_average()
            print(f"{'Name':<15} {'Average':<10} {'Grade':<6}")
            print("-" * 35)
            for s in sorted_students:
                print(f"{s.name:<15} {s.average():<10.2f} {s.grade():<6}")
        elif choice == '6':
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
