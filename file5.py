def add_student():
    with open("students.txt", "a") as f:
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = input("Enter Marks: ")

        f.write(roll + "," + name + "," + marks + "\n")
        print("✅ Student record added successfully\n")


def view_students():
    try:
        with open("students.txt", "r") as f:
            print("\n📋 Student Records:")
            print("Roll | Name | Marks")
            print("--------------------")
            for line in f:
                roll, name, marks = line.strip().split(",")
                print(roll, "|", name, "|", marks)
            print()
    except FileNotFoundError:
        print("❌ No records found\n")


def search_student():
    roll_no = input("Enter roll number to search: ")
    found = False

    try:
        with open("students.txt", "r") as f:
            for line in f:
                roll, name, marks = line.strip().split(",")
                if roll == roll_no:
                    print("\n🎯 Student Found")
                    print("Roll:", roll)
                    print("Name:", name)
                    print("Marks:", marks, "\n")
                    found = True
                    break

        if not found:
            print("❌ Student not found\n")

    except FileNotFoundError:
        print("❌ File not found\n")


# Main Menu
while True:
    print("===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("👋 Exiting program")
        break
    else:
        print("❌ Invalid choice\n")
