class ExamResult:
    def __init__(self, student_id, student_name, marks):
        self.student_id = student_id
        self.student_name = student_name
        self.marks = marks

    def total_marks(self):
        return sum(self.marks.values())

    def average_marks(self):
        return self.total_marks() / len(self.marks) if self.marks else 0

    def grade(self):
        avg = self.average_marks()
        if avg >= 90: return 'A+'
        elif avg >= 80: return 'A'
        elif avg >= 70: return 'B'
        elif avg >= 60: return 'C'
        elif avg >= 50: return 'D'
        else: return 'F'

    def get_subject_grades(self):
        grades = {}
        for subject, marks in self.marks.items():
            if marks >= 90: grades[subject] = 'A+'
            elif marks >= 80: grades[subject] = 'A'
            elif marks >= 70: grades[subject] = 'B'
            elif marks >= 60: grades[subject] = 'C'
            elif marks >= 50: grades[subject] = 'D'
            else: grades[subject] = 'F'
        return grades


class ExamResultProcessor:
    def __init__(self):
        self.results = {}

    def add_result(self, student_id, student_name, marks):
        self.results[student_id] = ExamResult(student_id, student_name, marks)
        print(f"Result added for {student_name}!")

    def update_result(self, student_id):
        if student_id in self.results:
            result = self.results[student_id]
            print(f"Updating marks for {result.student_name}")
            new_marks = {}
            for subject in result.marks:
                try:
                    marks = float(input(f"Enter marks for {subject}: "))
                    new_marks[subject] = marks
                except ValueError:
                    print("Invalid input!")
                    return
            result.marks = new_marks
            print("Marks updated!")
        else:
            print("Student not found!")

    def show_result(self, student_id):
        if student_id in self.results:
            r = self.results[student_id]
            print(f"\n--- Exam Result ---")
            print(f"Student: {r.student_name} (ID: {r.student_id})")
            print(f"\n{'Subject':<15} {'Marks':<10} {'Grade':<6}")
            print("-" * 35)
            for subject, marks in r.marks.items():
                grade = r.get_subject_grades()[subject]
                print(f"{subject:<15} {marks:<10.2f} {grade:<6}")
            print("-" * 35)
            print(f"Total Marks: {r.total_marks():.2f}")
            print(f"Average Marks: {r.average_marks():.2f}")
            print(f"Overall Grade: {r.grade()}")
        else:
            print("Student not found!")

    def show_all_results(self):
        print(f"\n{'ID':<8} {'Name':<15} {'Total':<10} {'Average':<10} {'Grade':<6}")
        print("-" * 55)
        for r in self.results.values():
            print(f"{r.student_id:<8} {r.student_name:<15} {r.total_marks():<10.2f} {r.average_marks():<10.2f} {r.grade():<6}")

    def get_topper(self):
        return max(self.results.values(), key=lambda r: r.total_marks())

    def get_statistics(self):
        totals = [r.total_marks() for r in self.results.values()]
        return {
            'highest': max(totals),
            'lowest': min(totals),
            'average': sum(totals) / len(totals)
        }

    def run(self):
        while True:
            print("\n=== Online Exam Result Processor ===")
            print("1. Add Result")
            print("2. Update Result")
            print("3. View Student Result")
            print("4. View All Results")
            print("5. Show Topper")
            print("6. Show Statistics")
            print("7. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                student_id = input("Enter Student ID: ")
                student_name = input("Enter Student Name: ")
                num_subjects = int(input("Number of subjects: "))
                marks = {}
                for _ in range(num_subjects):
                    subject = input("Enter subject name: ")
                    try:
                        mark = float(input(f"Enter marks for {subject}: "))
                        marks[subject] = mark
                    except ValueError:
                        print("Invalid input!")
                self.add_result(student_id, student_name, marks)
            elif choice == '2':
                student_id = input("Enter Student ID: ")
                self.update_result(student_id)
            elif choice == '3':
                student_id = input("Enter Student ID: ")
                self.show_result(student_id)
            elif choice == '4':
                self.show_all_results()
            elif choice == '5':
                topper = self.get_topper()
                print(f"Topper: {topper.student_name} with {topper.total_marks():.2f} marks")
            elif choice == '6':
                stats = self.get_statistics()
                print(f"\nStatistics:")
                print(f"  Highest: {stats['highest']:.2f}")
                print(f"  Lowest: {stats['lowest']:.2f}")
                print(f"  Average: {stats['average']:.2f}")
            elif choice == '7':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    processor = ExamResultProcessor()
    processor.run()
