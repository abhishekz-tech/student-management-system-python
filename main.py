# =========================================
# Beginner Student Management System
# =========================================

# importing libraries

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


# =========================================
# DATABASE CONNECTION
# =========================================

# creating database connection

connection = sqlite3.connect("students.db")

# creating cursor

cursor = connection.cursor()

# creating table

cursor.execute("""

CREATE TABLE IF NOT EXISTS students(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT,
    marks REAL

)

""")

connection.commit()


# =========================================
# MAIN PROGRAM
# =========================================

while True:

    print("\n")
    print("=================================")
    print(" STUDENT MANAGEMENT SYSTEM ")
    print("=================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Student Statistics")
    print("6. Export CSV File")
    print("7. Generate Chart")
    print("8. Exit")

    print("=================================")

    choice = input("Enter Your Choice : ")


    # =====================================
    # ADD STUDENT
    # =====================================

    if choice == "1":

        print("\nADD NEW STUDENT")

        name = input("Enter Student Name : ")

        age = int(input("Enter Age : "))

        course = input("Enter Course : ")

        marks = float(input("Enter Marks : "))

        cursor.execute("""

        INSERT INTO students(name, age, course, marks)
        VALUES(?,?,?,?)

        """, (name, age, course, marks))

        connection.commit()

        print("\nStudent Added Successfully")


    # =====================================
    # VIEW STUDENTS
    # =====================================

    elif choice == "2":

        print("\nALL STUDENTS")

        cursor.execute("SELECT * FROM students")

        data = cursor.fetchall()

        if len(data) == 0:

            print("\nNo Student Found")

        else:

            for student in data:

                print("\n----------------------")

                print("ID     :", student[0])

                print("Name   :", student[1])

                print("Age    :", student[2])

                print("Course :", student[3])

                print("Marks  :", student[4])

                # grade logic

                if student[4] >= 90:

                    print("Grade  : A")

                elif student[4] >= 75:

                    print("Grade  : B")

                elif student[4] >= 50:

                    print("Grade  : C")

                else:

                    print("Grade  : Fail")


    # =====================================
    # SEARCH STUDENT
    # =====================================

    elif choice == "3":

        search_name = input("\nEnter Student Name : ")

        cursor.execute("""

        SELECT * FROM students
        WHERE name=?

        """, (search_name,))

        student = cursor.fetchone()

        if student is None:

            print("\nStudent Not Found")

        else:

            print("\nSTUDENT FOUND")

            print("ID     :", student[0])

            print("Name   :", student[1])

            print("Age    :", student[2])

            print("Course :", student[3])

            print("Marks  :", student[4])


    # =====================================
    # DELETE STUDENT
    # =====================================

    elif choice == "4":

        delete_name = input("\nEnter Student Name : ")

        cursor.execute("""

        DELETE FROM students
        WHERE name=?

        """, (delete_name,))

        connection.commit()

        print("\nStudent Deleted Successfully")


    # =====================================
    # STUDENT STATISTICS
    # =====================================

    elif choice == "5":

        cursor.execute("SELECT marks FROM students")

        marks_data = cursor.fetchall()

        if len(marks_data) == 0:

            print("\nNo Data Available")

        else:

            marks_list = []

            for value in marks_data:

                marks_list.append(value[0])

            total_students = len(marks_list)

            average_marks = sum(marks_list) / total_students

            highest_marks = max(marks_list)

            lowest_marks = min(marks_list)

            print("\nSTUDENT STATISTICS")

            print("Total Students :", total_students)

            print("Average Marks  :", round(average_marks, 2))

            print("Highest Marks  :", highest_marks)

            print("Lowest Marks   :", lowest_marks)


    # =====================================
    # EXPORT CSV FILE
    # =====================================

    elif choice == "6":

        cursor.execute("SELECT * FROM students")

        data = cursor.fetchall()

        dataframe = pd.DataFrame(data, columns=[

            "ID",
            "Name",
            "Age",
            "Course",
            "Marks"

        ])

        dataframe.to_csv("student_report.csv", index=False)

        print("\nCSV File Exported Successfully")


    # =====================================
    # GENERATE GRAPH
    # =====================================

    elif choice == "7":

        cursor.execute("SELECT name, marks FROM students")

        data = cursor.fetchall()

        if len(data) == 0:

            print("\nNo Data Found")

        else:

            names = []

            marks = []

            for item in data:

                names.append(item[0])

                marks.append(item[1])

            plt.figure(figsize=(10, 5))

            plt.bar(names, marks)

            plt.xlabel("Student Names")

            plt.ylabel("Marks")

            plt.title("Student Performance Chart")

            plt.xticks(rotation=45)

            plt.tight_layout()

            plt.show()


    # =====================================
    # EXIT
    # =====================================

    elif choice == "8":

        print("\nProgram Closed")

        break


    # =====================================
    # INVALID CHOICE
    # =====================================

    else:

        print("\nInvalid Choice")


# =========================================
# CLOSE DATABASE
# =========================================

connection.close()