<div align="center">

# 🎓 Student Management System using Python

<img src="https://cdn-icons-png.flaticon.com/512/3135/3135755.png" width="120">

### 🚀 Beginner Friendly Python Project for Learning & Practice

<p align="center">
  <img src="https://img.shields.io/badge/Python-Programming-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/SQLite-Database-green?style=for-the-badge&logo=sqlite">
  <img src="https://img.shields.io/badge/Pandas-Data%20Handling-orange?style=for-the-badge&logo=pandas">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-red?style=for-the-badge">
</p>

<p align="center">
A beginner-level Python project developed to practice database operations, CRUD functionality, CSV report generation, and data visualization while improving real-world programming skills.
</p>

</div>

---

# 📌 About The Project

The **Student Management System** is a command-line based Python application designed for managing student records efficiently using SQLite database integration.

This project was created as part of continuous hands-on practice to strengthen:
- Python fundamentals
- Database handling
- Programming logic
- Problem-solving skills
- Real-world implementation concepts

The system allows users to perform operations such as:
- Adding student records
- Viewing student data
- Searching students
- Deleting records
- Generating statistics
- Exporting CSV reports
- Visualizing performance charts

---

# 🎯 Project Goals

✨ Strengthen Python Programming Skills  
✨ Learn SQLite Database Connectivity  
✨ Practice CRUD Operations  
✨ Improve Logical Thinking  
✨ Understand CSV File Handling  
✨ Learn Data Visualization Basics  
✨ Build Beginner Portfolio Projects  
✨ Maintain GitHub Consistency  

---

# 🌟 Project Features

<div align="center">

| Feature | Description |
|---|---|
| ➕ Add Student | Store student records into database |
| 📋 View Students | Display all student records |
| 🔍 Search Student | Find students using names |
| ❌ Delete Student | Remove student records |
| 📊 Statistics Dashboard | Generate student statistics |
| 📁 CSV Export | Export records into CSV file |
| 📈 Performance Chart | Visualize marks using graphs |

</div>

---

# 🛠️ Technologies Used

<div align="center">

| Technology | Purpose |
|---|---|
| 🐍 Python | Core Programming Language |
| 🗄️ SQLite3 | Database Management |
| 📊 Pandas | CSV Export & Data Handling |
| 📈 Matplotlib | Graph & Visualization |

</div>

---

# 📂 Project Structure

```bash
student-management-system-python/
│
├── main.py
├── student_report.csv
├── README.md
```

---

# ⚙️ Installation & Setup

## 🔹 Step 1 — Clone Repository

```bash
git clone https://github.com/abhishekz-tech/student-management-system-python.git
```

---

## 🔹 Step 2 — Install Required Libraries

```bash
pip install pandas matplotlib
```

---

## 🔹 Step 3 — Run the Program

```bash
python main.py
```

---

# 💻 System Workflow

```text
=================================
 STUDENT MANAGEMENT SYSTEM
=================================

1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Student Statistics
6. Export CSV File
7. Generate Chart
8. Exit

=================================
```

---

# 🧠 Detailed Code Explanation

# 🔹 SQLite Database Connection

```python
connection = sqlite3.connect("students.db")
cursor = connection.cursor()
```

### 📌 Purpose
This section connects Python with the SQLite database and creates a cursor object to execute SQL queries.

---

# 🔹 Table Creation

```python
cursor.execute("""

CREATE TABLE IF NOT EXISTS students(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT,
    marks REAL

)

""")
```

### 📌 Purpose
Creates a database table named `students` for storing student records permanently.

---

# 🔹 Insert Student Data

```python
cursor.execute("""

INSERT INTO students(name, age, course, marks)
VALUES(?,?,?,?)

""", (name, age, course, marks))
```

### 📌 Purpose
Stores student information inside the database.

---

# 🔹 Fetch Student Records

```python
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()
```

### 📌 Purpose
Retrieves all stored student records from the database.

---

# 🔹 Search Student Records

```python
cursor.execute("""

SELECT * FROM students
WHERE name=?

""", (search_name,))
```

### 📌 Purpose
Searches student information using student names.

---

# 🔹 Delete Student Records

```python
cursor.execute("""

DELETE FROM students
WHERE name=?

""", (delete_name,))
```

### 📌 Purpose
Deletes selected student records from the database.

---

# 🔹 CSV Report Export

```python
dataframe.to_csv("student_report.csv", index=False)
```

### 📌 Purpose
Exports all student records into CSV format for reporting and data handling practice.

---

# 🔹 Data Visualization

```python
plt.bar(names, marks)
```

### 📌 Purpose
Generates graphical charts for visualizing student performance.

---

# 🚀 Development Journey

## 🔹 Project Motivation

The project was started to practice Python programming through practical implementation instead of only theoretical learning.

The main focus was to build a beginner-friendly project capable of handling real-world functionalities such as:
- Database management
- Data storage
- Report generation
- Data visualization

---

## 🔹 Development Process

The project was developed step-by-step by implementing:

✔️ SQLite Database Integration  
✔️ CRUD Functionalities  
✔️ Student Record Management  
✔️ CSV File Export  
✔️ Statistics Calculations  
✔️ Performance Visualization  

---

## 🔹 Final Outcome

Successfully created a functional Student Management System capable of:
- Managing student data efficiently
- Performing CRUD operations
- Exporting reports
- Generating analytical charts

The project also improved:
- Coding consistency
- Programming confidence
- Problem-solving ability
- Database understanding
- GitHub project management

---

# 📚 Concepts Practiced

<div align="center">

| Python Concepts | Database Concepts | Data Concepts |
|---|---|---|
| Variables | SQLite3 | CSV Handling |
| Loops | CRUD Operations | Data Visualization |
| Conditions | Database Queries | Data Export |
| Functions | Table Creation | Charts & Analytics |

</div>

---

# 🌱 Future Improvements

🔹 Update Student Feature  
🔹 Login Authentication  
🔹 GUI using Tkinter  
🔹 Flask Web Application  
🔹 Advanced Dashboard  
🔹 PDF Report Generation  
🔹 Attendance Tracking  
🔹 Grade Prediction System  

---

# 🎯 Learning Outcomes

This project helped in:
- Improving Python understanding
- Learning database operations
- Practicing real coding workflow
- Strengthening logical thinking
- Building consistency on GitHub
- Creating beginner portfolio projects

---

# 🤝 Contribution

Suggestions and improvements are always welcome.

---

# 👨‍💻 Author

<div align="center">

## Abhishek

🔗 GitHub: https://github.com/abhishekz-tech

</div>

---

<div align="center">

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

### 🚀 Thank You for Visiting the Repository

</div>
