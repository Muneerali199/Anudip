from datetime import datetime


class AttendanceRecord:
    def __init__(self, date, status):
        self.date = date
        self.status = status


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.attendance = []

    def mark_present(self, date):
        self.attendance.append(AttendanceRecord(date, 'Present'))

    def mark_absent(self, date):
        self.attendance.append(AttendanceRecord(date, 'Absent'))

    def get_attendance_percentage(self):
        if not self.attendance:
            return 0
        present = sum(1 for a in self.attendance if a.status == 'Present')
        return (present / len(self.attendance)) * 100

    def get_total_present(self):
        return sum(1 for a in self.attendance if a.status == 'Present')

    def get_total_absent(self):
        return sum(1 for a in self.attendance if a.status == 'Absent')


class AttendanceTracker:
    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name):
        if student_id not in self.students:
            self.students[student_id] = Student(student_id, name)
            print(f"Student {name} added!")
        else:
            print("Student already exists!")

    def mark_attendance(self, date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        print(f"\nMarking attendance for {date}")
        for sid, student in self.students.items():
            status = input(f"{student.name} (P/A): ").upper()
            if status == 'P':
                student.mark_present(date)
            elif status == 'A':
                student.mark_absent(date)

    def show_student_attendance(self, student_id):
        if student_id in self.students:
            s = self.students[student_id]
            print(f"\nAttendance for {s.name} (ID: {s.student_id})")
            print(f"Total Present: {s.get_total_present()}")
            print(f"Total Absent: {s.get_total_absent()}")
            print(f"Attendance %: {s.get_attendance_percentage():.2f}%")
        else:
            print("Student not found!")

    def show_all_attendance(self):
        print(f"\n{'ID':<8} {'Name':<15} {'Present':<10} {'Absent':<10} {'Percentage':<12}")
        print("-" * 60)
        for sid, s in self.students.items():
            print(f"{sid:<8} {s.name:<15} {s.get_total_present():<10} {s.get_total_absent():<10} {s.get_attendance_percentage():.2f}%")

    def run(self):
        while True:
            print("\n=== Attendance Tracker ===")
            print("1. Add Student")
            print("2. Mark Attendance")
            print("3. View Student Attendance")
            print("4. View All Attendance")
            print("5. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                sid = input("Enter Student ID: ")
                name = input("Enter Student Name: ")
                self.add_student(sid, name)
            elif choice == '2':
                date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
                if not date:
                    date = None
                self.mark_attendance(date)
            elif choice == '3':
                sid = input("Enter Student ID: ")
                self.show_student_attendance(sid)
            elif choice == '4':
                self.show_all_attendance()
            elif choice == '5':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    tracker = AttendanceTracker()
    tracker.run()
