import csv
import os
from datetime import datetime
from typing import List, Dict, Optional

class Student:
    """Student class representing a student with grades"""
    
    def _init_(self, student_id: int, name: str, math_grade: float = 0.0, 
                 science_grade: float = 0.0, english_grade: float = 0.0):
        self.student_id = student_id
        self.name = name
        self.grades = {
            'math': math_grade,
            'science': science_grade,
            'english': english_grade
        }
    
    def calculate_average(self) -> float:
        """Calculate average grade"""
        total = sum(self.grades.values())
        return round(total / len(self.grades), 2)
    
    def to_dict(self) -> Dict:
        """Convert student to dictionary"""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'math_grade': self.grades['math'],
            'science_grade': self.grades['science'],
            'english_grade': self.grades['english'],
            'average_grade': self.calculate_average()
        }
    
    def _str_(self) -> str:
        return (f"ID: {self.student_id} | Name: {self.name} | "
                f"Math: {self.grades['math']} | Science: {self.grades['science']} | "
                f"English: {self.grades['english']} | Average: {self.calculate_average()}")


class GradeManager:
    """Grade Manager to handle student operations"""
    
    def _init_(self, data_file: str = 'data/students.csv'):
        self.data_file = data_file
        self.students = {}
        self.load_students()
    
    def load_students(self) -> None:
        """Load students from CSV file"""
        if not os.path.exists(self.data_file):
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            return
        
        try:
            with open(self.data_file, 'r', newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    student_id = int(row['student_id'])
                    student = Student(
                        student_id=student_id,
                        name=row['name'],
                        math_grade=float(row['math_grade']),
                        science_grade=float(row['science_grade']),
                        english_grade=float(row['english_grade'])
                    )
                    self.students[student_id] = student
            print(f"✅ Loaded {len(self.students)} students from {self.data_file}")
        except FileNotFoundError:
            print("📁 Data file not found. Starting with empty database.")
        except Exception as e:
            print(f"❌ Error loading students: {e}")
    
    def save_students(self) -> None:
        """Save students to CSV file"""
        try:
            with open(self.data_file, 'w', newline='') as file:
                fieldnames = ['student_id', 'name', 'math_grade', 
                             'science_grade', 'english_grade', 'average_grade']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                
                writer.writeheader()
                for student in self.students.values():
                    writer.writerow(student.to_dict())
            
            print(f"💾 Saved {len(self.students)} students to {self.data_file}")
        except Exception as e:
            print(f"❌ Error saving students: {e}")
    
    def add_student(self) -> None:
        """Add a new student"""
        print("\n" + "="*50)
        print("ADD NEW STUDENT")
        print("="*50)
        
        try:
            # Generate new ID
            new_id = max(self.students.keys(), default=0) + 1
            
            name = input("Enter student name: ").strip()
            if not name:
                print("❌ Name cannot be empty!")
                return
            
            print("Enter grades (0-100):")
            math_grade = float(input("Math grade: "))
            science_grade = float(input("Science grade: "))
            english_grade = float(input("English grade: "))
            
            # Validate grades
            for grade in [math_grade, science_grade, english_grade]:
                if not 0 <= grade <= 100:
                    print("❌ Grades must be between 0 and 100!")
                    return
            
            student = Student(
                student_id=new_id,
                name=name,
                math_grade=math_grade,
                science_grade=science_grade,
                english_grade=english_grade
            )
            
            self.students[new_id] = student
            self.save_students()
            
            print(f"✅ Student '{name}' added successfully with ID: {new_id}")
            print(f"📊 Average grade: {student.calculate_average()}")
            
        except ValueError:
            print("❌ Invalid input! Please enter valid numbers for grades.")
        except Exception as e:
            print(f"❌ Error adding student: {e}")
    
    def view_all_students(self) -> None:
        """Display all students"""
        print("\n" + "="*60)
        print("ALL STUDENTS")
        print("="*60)
        
        if not self.students:
            print("📭 No students found in the database.")
            return
        
        print(f"{'ID':<5} {'Name':<20} {'Math':<8} {'Science':<10} {'English':<10} {'Average':<10}")
        print("-"*60)
        
        for student in sorted(self.students.values(), key=lambda x: x.student_id):
            print(f"{student.student_id:<5} {student.name:<20} "
                  f"{student.grades['math']:<8} {student.grades['science']:<10} "
                  f"{student.grades['english']:<10} {student.calculate_average():<10}")
        
        print("-"*60)
        print(f"Total students: {len(self.students)}")
    
    def update_student(self) -> None:
        """Update student information"""
        print("\n" + "="*50)
        print("UPDATE STUDENT")
        print("="*50)
        
        self.view_all_students()
        
        try:
            student_id = int(input("\nEnter student ID to update: "))
            
            if student_id not in self.students:
                print(f"❌ Student with ID {student_id} not found!")
                return
            
            student = self.students[student_id]
            print(f"\nCurrent details for {student.name}:")
            print(student)
            
            print("\nEnter new details (leave blank to keep current value):")
            
            new_name = input(f"Name [{student.name}]: ").strip()
            if new_name:
                student.name = new_name
            
            print("Enter new grades (0-100, leave blank to keep current):")
            
            for subject in ['math', 'science', 'english']:
                current_grade = student.grades[subject]
                new_grade = input(f"{subject.capitalize()} grade [{current_grade}]: ").strip()
                
                if new_grade:
                    try:
                        grade_float = float(new_grade)
                        if 0 <= grade_float <= 100:
                            student.grades[subject] = grade_float
                        else:
                            print(f"❌ {subject} grade must be between 0 and 100!")
                            return
                    except ValueError:
                        print(f"❌ Invalid {subject} grade!")
                        return
            
            self.save_students()
            print(f"✅ Student '{student.name}' updated successfully!")
            print(f"📊 New average grade: {student.calculate_average()}")
            
        except ValueError:
            print("❌ Invalid student ID! Please enter a number.")
        except Exception as e:
            print(f"❌ Error updating student: {e}")
    
    def delete_student(self) -> None:
        """Delete a student"""
        print("\n" + "="*50)
        print("DELETE STUDENT")
        print("="*50)
        
        self.view_all_students()
        
        try:
            student_id = int(input("\nEnter student ID to delete: "))
            
            if student_id not in self.students:
                print(f"❌ Student with ID {student_id} not found!")
                return
            
            student_name = self.students[student_id].name
            
            confirm = input(f"Are you sure you want to delete '{student_name}'? (y/n): ").lower()
            if confirm == 'y':
                del self.students[student_id]
                self.save_students()
                print(f"✅ Student '{student_name}' deleted successfully!")
            else:
                print("❌ Deletion cancelled.")
                
        except ValueError:
            print("❌ Invalid student ID! Please enter a number.")
        except Exception as e:
            print(f"❌ Error deleting student: {e}")
    
    def show_statistics(self) -> None:
        """Show grade statistics"""
        print("\n" + "="*50)
        print("GRADE STATISTICS")
        print("="*50)
        
        if not self.students:
            print("📭 No students found in the database.")
            return
        
        # Calculate statistics
        total_students = len(self.students)
        
        averages = [student.calculate_average() for student in self.students.values()]
        overall_average = sum(averages) / len(averages) if averages else 0
        
        top_students = sorted(self.students.values(), 
                             key=lambda x: x.calculate_average(), 
                             reverse=True)[:3]
        
        # Subject averages
        math_avg = sum(student.grades['math'] for student in self.students.values()) / total_students
        science_avg = sum(student.grades['science'] for student in self.students.values()) / total_students
        english_avg = sum(student.grades['english'] for student in self.students.values()) / total_students
        
        print(f"📊 Total Students: {total_students}")
        print(f"📈 Overall Average Grade: {overall_average:.2f}")
        print(f"\n📚 Subject Averages:")
        print(f"   Math: {math_avg:.2f}")
        print(f"   Science: {science_avg:.2f}")
        print(f"   English: {english_avg:.2f}")
        
        print("\n🏆 Top 3 Students:")
        for i, student in enumerate(top_students, 1):
            print(f"   {i}. {student.name} (ID: {student.student_id}) - Average: {student.calculate_average()}")
    
    def find_student(self) -> None:
        """Find student by name or ID"""
        print("\n" + "="*50)
        print("FIND STUDENT")
        print("="*50)
        
        search_type = input("Search by (1) ID or (2) Name? Enter 1 or 2: ")
        
        if search_type == '1':
            try:
                student_id = int(input("Enter student ID: "))
                if student_id in self.students:
                    student = self.students[student_id]
                    print("\n" + "="*40)
                    print("STUDENT FOUND")
                    print("="*40)
                    print(student)
                else:
                    print(f"❌ Student with ID {student_id} not found!")
            except ValueError:
                print("❌ Invalid ID! Please enter a number.")
        
        elif search_type == '2':
            search_name = input("Enter student name (or part of name): ").lower().strip()
            found_students = []
            
            for student in self.students.values():
                if search_name in student.name.lower():
                    found_students.append(student)
            
            if found_students:
                print(f"\n✅ Found {len(found_students)} student(s):")
                print("="*60)
                for student in found_students:
                    print(student)
                print("="*60)
            else:
                print(f"❌ No students found with name containing '{search_name}'")
        else:
            print("❌ Invalid choice! Please enter 1 or 2.")


def display_menu() -> None:
    """Display main menu"""
    print("\n" + "="*50)
    print("STUDENT GRADE MANAGEMENT SYSTEM")
    print("="*50)
    print("1. 📝 Add New Student")
    print("2. 👀 View All Students")
    print("3. 🔍 Find Student")
    print("4. ✏  Update Student")
    print("5. 🗑  Delete Student")
    print("6. 📊 View Statistics")
    print("7. 💾 Save Data")
    print("8. 📂 Load Data")
    print("9. ❌ Exit")
    print("="*50)


def main():
    """Main program function"""
    manager = GradeManager()
    
    while True:
        display_menu()
        
        choice = input("\nEnter your choice (1-9): ").strip()
        
        if choice == '1':
            manager.add_student()
        elif choice == '2':
            manager.view_all_students()
        elif choice == '3':
            manager.find_student()
        elif choice == '4':
            manager.update_student()
        elif choice == '5':
            manager.delete_student()
        elif choice == '6':
            manager.show_statistics()
        elif choice == '7':
            manager.save_students()
        elif choice == '8':
            manager.load_students()
        elif choice == '9':
            print("\n👋 Thank you for using Student Grade Management System!")
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice! Please enter a number between 1 and 9.")
        
        input("\nPress Enter to continue...")


if __name__ == "_main_":
    main()
