class Student:
    def __init__(self, name , marks):
        self.name = name
        self.marks = marks

students = []

def add_student():
    name = input("Enter name: ")
    try:
        marks = int(input("Enter marks: "))
    except:
        print("Invalid marks")
        return
    
    s = Student(name , marks)
    students.append(s)
    print("Student Added!")

def view_students():
    if not students:
        print("No students found")
        return
    
    for i , s in enumerate(students):
        print(f"{i+1}. {s.name} - {s.marks}")

def search_student():
    name = input("Enter name to search:")
    found = False

    for s in students:
        if s.name.lower() == name.lower():
            print(f"Found: {s.name} - {s.marks}")
            found = True

    if not found:
        print("Student not found")

def sort_students():
    students.sort(key=lambda x: x.marks , reverse=True)
    print("✅ Sorted by marks (High → Low)")
    view_students()   # 🔥 ADD THIS

def delete_student():
    if not students:
        print("❌ No students to delete")
        return

    view_students()

    try:
        index = int(input("Enter student number: ")) - 1

        if 0 <= index < len(students):
            removed = students.pop(index)
            print(f"🗑 Deleted: {removed.name}")
        else:
            print("❌ Invalid student number")

    except:
        print("❌ Invalid input")

def menu():
    while True:
        print("\n1.Add Student")
        print("2. view Students")
        print("3. Search Student")
        print("4.Sort Students")
        print("5 . Delete Student")
        print("6.Exit")

        choice = input("Enter choice : ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            sort_students()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Goodbye")
            break
        else:
            print("Invalid Choice")
menu()



