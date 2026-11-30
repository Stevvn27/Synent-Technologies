import json
import os

DATA_FILE = "students.json"

def load_data():
    """Loads student records from the JSON file if it exists."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("⚠️ Warning: Data file was corrupted or empty. Starting with a fresh record list.")
            return []
    return []

def save_data(students):
    """Saves student records to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)

def show_menu():
    print("\n" + "=" * 45)
    print("   SYNENT PYTHON TASK 7: STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("  1. View All Students")
    print("  2. Add New Student")
    print("  3. Update Student Record")
    print("  4. Delete Student Record")
    print("  5. Exit & Save")
    print("-" * 45)

def student_management_app():
    students = load_data()

    while True:
        show_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == '1':
            print("\n" + "=" * 50)
            print("                ENROLLED STUDENTS")
            print("=" * 50)
            if not students:
                print("No student records found.")
            else:
                for idx, s in enumerate(students, start=1):
                    print(f"  {idx}. ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']} | Major: {s['major']}")
            print("-" * 50)

        elif choice == '2':
            print("\n--- ADD NEW STUDENT ---")
            student_id = input("Enter Student ID (e.g., S101): ").strip()
            
            # Check if ID already exists
            if any(s['id'] == student_id for s in students):
                print(f"⚠️ Error: Student with ID '{student_id}' already exists.")
                continue

            name = input("Enter Full Name: ").strip()
            
            try:
                age = int(input("Enter Age: ").strip())
                grade = float(input("Enter GPA / Grade (e.g., 3.8): ").strip())
            except ValueError:
                print("⚠️ Invalid input for age or grade. Please enter numbers.")
                continue

            major = input("Enter Major / Department: ").strip()

            new_student = {
                "id": student_id,
                "name": name,
                "age": age,
                "grade": grade,
                "major": major
            }

            students.append(new_student)
            save_data(students)
            print(f"✅ Successfully added student: {name}")

        elif choice == '3':
            if not students:
                print("\n⚠️ No student records available to update.")
                continue

            print("\n--- UPDATE STUDENT RECORD ---")
            student_id = input("Enter the Student ID of the record you want to update: ").strip()
            
            target_student = None
            for s in students:
                if s['id'] == student_id:
                    target_student = s
                    break

            if not target_student:
                print(f"⚠️ Error: No student found with ID '{student_id}'.")
                continue

            print(f"Found: {target_student['name']}. Leave blank to keep existing values.")
            
            new_name = input(f"Enter new name [{target_student['name']}]: ").strip()
            new_age_input = input(f"Enter new age [{target_student['age']}]: ").strip()
            new_grade_input = input(f"Enter new grade [{target_student['grade']}]: ").strip()
            new_major = input(f"Enter new major [{target_student['major']}]: ").strip()

            if new_name:
                target_student['name'] = new_name
            if new_age_input:
                try:
                    target_student['age'] = int(new_age_input)
                except ValueError:
                    print("⚠️ Invalid age entered. Keeping previous value.")
            if new_grade_input:
                try:
                    target_student['grade'] = float(new_grade_input)
                except ValueError:
                    print("⚠️ Invalid grade entered. Keeping previous value.")
            if new_major:
                target_student['major'] = new_major

            save_data(students)
            print("✅ Student record updated successfully!")

        elif choice == '4':
            if not students:
                print("\n⚠️ No student records available to delete.")
                continue

            print("\n--- DELETE STUDENT RECORD ---")
            student_id = input("Enter the Student ID of the student to delete: ").strip()
            
            initial_count = len(students)
            students = [s for s in students if s['id'] != student_id]

            if len(students) < initial_count:
                save_data(students)
                print(f"🗑️ Successfully deleted student with ID '{student_id}'.")
            else:
                print(f"⚠️ Error: No student found with ID '{student_id}'.")

        elif choice == '5':
            save_data(students)
            print("\nData saved successfully. Exiting Student Management System. Good luck with Task 7!")
            break
        else:
            print("⚠️ Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    student_management_app()