import json
import os

students = []

def prompt_for_students():
    while True:
        print()
        print("\nEnter student details:")
        name = input("Name: ")
        age = input("Age: ")
        grade = input("Grade: ")

        student = {
            "name": name,
            "age": age,
            "grade": grade
        }

        students.append(student)

        more = input("Add another student? (yes/no): ").strip().lower()
        if more != 'yes':
            break

    return students

def main_menu():
    user_choice = 0
    menu_options = ["Add Students", "Show Students", "Exit"]
    choices = [1,2,3]

    print()
    while user_choice not in choices:
        i = 0
        for option in menu_options:
            i = i + 1
            print(f"{i} - {option}")
        try:
            user_choice = int(input(f"Please choose one {choices}"))
        except:
            print("Invalid input. Please try again.")
   
    return user_choice

def go():
    global students
    # Check if the file exists before trying to read it
    filename = 'FileIO/students.json'
    if(os.path.exists(filename)):
        with open(filename, 'r') as file:
            students = json.load(file)
    keep_going = True
    while keep_going:
        option = main_menu()

        match option:
            case 1:
                students = prompt_for_students()
            case 2:
                print("\nStudent Information:")
                print_students()
            case 3:
                with open(filename, 'w') as file:
                    json.dump(students, file, indent=4)  # 'indent' makes it human-readable
                keep_going = False

def print_students():
    print()
    i = 0
    for student in students:
        i = i + 1
        print(f"{i}. Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")

go()