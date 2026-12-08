
# =====================================================
# Project: Student Marks Management System
# Internship: YuvaIntern - Week 2
# Objective: Debugging and Troubleshooting
# =====================================================

# This list stores all student records.
students = []


# Function to display the main menu.
def show_menu():
    print("\n===== STUDENT MARKS SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Save Students")
    print("4. Exit")

# Function to load previously saved student records.
def load_students():

    try:
        with open("students.txt", "r") as file:

            for line_number, line in enumerate(file, start=1):

                # Remove extra spaces and newline characters.
                line = line.strip()

                # Skip empty lines.
                if not line:
                    continue

                try:
                    # Separate student name and marks.
                    name, marks_text = line.rsplit(", ", 1)

                    marks = int(marks_text)

                    # Validate loaded student details.
                    if not name.strip() or marks < 0 or marks > 100:
                        raise ValueError

                    student = {
                        "name": name.strip(),
                        "marks": marks
                    }

                    students.append(student)

                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")

        print("Student records loaded successfully!")

    except FileNotFoundError:
        print("No saved student records found.")

    except OSError as error:
        print("Error while reading student records:", error)

# Function to add a new student record.
def add_student():

    name = input("Enter student name: ")

    if name.strip() == "":
        print("Error! Student name cannot be empty.")
        return

    marks_input = input("Enter student marks: ")

    try:
        marks = int(marks_input)
    except ValueError:
        print("Invalid input! Please enter numeric marks.")
        return

    if marks < 0 or marks > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        return

    student = {
        "name": name.strip(),
        "marks": marks
    }

    students.append(student)

    print("Student added successfully!")


# Function to display all student records.
def view_students():

    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for index, student in enumerate(students, start=1):
        print(f"{index}. Name: {student['name']}, Marks: {student['marks']}")



# Function to save student records into a file.
def save_students():

    try:
        # Open the file in write mode.
        with open("students.txt", "w") as file:

            # Save each student record.
            for student in students:
                file.write(f"{student['name']}, {student['marks']}\n")

        print("Records saved successfully!")

    except OSError as error:
        print("Error while saving student records:", error)



# Main function controls program execution.
def main():

    while True:

        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            save_students()

        elif choice == "4":
            save_students()
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")


# Start program execution.
if __name__ == "__main__":
    load_students()
    main()
