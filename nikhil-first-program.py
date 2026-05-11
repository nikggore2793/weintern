import json
import os

FILE_NAME = "nikhil.json"
def load_data():

    if os.path.exists(FILE_NAME):
        file = open(FILE_NAME, "r")
        data = json.load(file)
        file.close()
        return data

    else:
        return []


def save_data(data):

    file = open(FILE_NAME, "w")
    json.dump(data, file, indent=4)
    file.close()

def validate_age(age):
    if age.isdigit():
        age = int(age)
        if age > 0:
            if age < 100:
                return True
            else:
                return False
        else:
            return False
    else:
        return False


def add_student():

    data = load_data()

    name = input("Enter Name: ")
    roll = input("Enter Roll Number: ")
    age = input("Enter Age: ")

    valid = validate_age(age)

    if valid == True:

        student = {}

        student["name"] = name
        student["roll"] = roll
        student["age"] = int(age)

        data.append(student)

        save_data(data)

        print("Student added successfully")

    else:
        print("Invalid age")


def view_students():

    data = load_data()

    if len(data) == 0:
        print("No records found.")
    else:
        print("\n----- Student Records -----")
        print("Roll\tName\t\tAge")
        for student in data:

            roll = student["roll"]
            name = student["name"]
            age = student["age"]

            print(roll, "\t", name, "\t\t", age)


def update_student():

    data = load_data()

    roll = input("Enter Roll Number to update: ")

    found = False

    for student in data:

        if student["roll"] == roll:

            found = True

            print("Student found!")

            new_name = input("Enter New Name: ")
            new_age = input("Enter New Age: ")

            valid = validate_age(new_age)

            if valid == True:

                student["name"] = new_name
                student["age"] = int(new_age)

                save_data(data)

                print("Student updated successfully!")

            else:
                print("Invalid age!")

    if found == False:
        print("Student not found!")

def delete_student():

    data = load_data()
    roll = input("Enter Roll Number to delete: ")

    new_data = []

    found = False

    # Loop through students
    for student in data:

        # Check roll number
        if student["roll"] == roll:

            found = True

        else:
            new_data.append(student)

    if found == True:

        
        save_data(new_data)

        print("Student deleted successfully!")

    else:
        print("Student not found!")


def menu():

    while True:

        print("\n===== Student Record System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            add_student()

        elif choice == "2":

            view_students()

        elif choice == "3":

            update_student()

        elif choice == "4":

            delete_student()

        elif choice == "5":

            print("Goodbye")

            break

        else:

            print("Invalid choice!")


menu()  