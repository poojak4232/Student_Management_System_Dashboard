# 🎓 Student Management System

A professional **Student Management System** built using Python, Streamlit, MySQL, Pandas, and Matplotlib. This application helps manage student records, track admissions, update student information, and analyze student data through interactive dashboards and visualizations.

## 📌 Project Overview

The Student Management System is designed to simplify student data management. It provides a user-friendly interface where users can add, view, search, update, and delete student records.

The application also includes a dashboard and analytics section to understand student information through key performance indicators (KPIs), charts, and summary reports.

## 🛠️ Technologies Used

- **Python** – Application development and business logic.
- **Streamlit** – Interactive web application interface.
- **MySQL** – Database management and data storage.
- **Pandas** – Data manipulation and analysis.
- **Matplotlib** – Data visualization and charts.

## ✨ Key Features

### 1. Dashboard
- Total number of students.
- Total number of courses.
- Male and female student counts.
- Course distribution chart.
- Gender distribution chart.
- Recent student admissions.

### 2. Add Student
- Register new students.
- Collect student details such as name, email, gender, age, course, city, and admission date.
- Input validation.
- Store records directly in MySQL.

### 3. View Students
- Display all student records.
- Search students by name or email.
- Filter students by course.
- Download student records in CSV format.

### 4. Update Student
- Select students using Student ID.
- Update existing student information.
- Validate updated information.
- Save changes directly to MySQL.

### 5. Delete Student
- Select a student record.
- Display selected student details.
- Confirmation before deletion.
- Delete records from the MySQL database.

### 6. Analytics
- Student age distribution.
- City-wise student distribution.
- Monthly admission trends.
- Course-wise student summary.
- Average student age.
- Course-based filtering.

## 📁 Project Structure

```text
student-management-system/
│
├── app.py
│   └── Main Streamlit application
│
├── db_config.py
│   └── MySQL database configuration
│
├── database.py
│   └── Database operations
│
├── requirements.txt
│   └── Project dependencies
│
└── README.md
    └── Project documentation
```

## 🗄️ Database Structure

**Database Name:** `student_management`

**Table Name:** `students`

| Column Name | Data Type |
|---|---|
| student_id | INT (Primary Key) |
| name | VARCHAR(100) |
| email | VARCHAR(100) |
| gender | VARCHAR(20) |
| age | INT |
| course | VARCHAR(100) |
| city | VARCHAR(100) |
| admission_date | DATE |

## ⚙️ Installation & Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
https://github.com/poojak4232/Student_Management_System_Dashboard
```

### Step 2: Open Project Folder

```bash
cd student-management-system
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure MySQL Database

Open MySQL and create the database:

```sql
CREATE DATABASE student_management;
```

Update your MySQL credentials in `db_config.py`:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "student_management"
}
```

**Note:** The `students` table is automatically created when the application starts.

### Step 5: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## 📊 Data Visualization

The project uses Matplotlib to present student information through different charts:

- Bar Chart – Course Distribution
- Pie Chart – Gender Distribution
- Histogram – Age Distribution
- Bar Chart – City Distribution
- Line Chart – Monthly Admission Trends

## 🔄 Application Workflow

1. User opens the Streamlit application.
2. Application connects to the MySQL database.
3. Student records are retrieved using SQL queries.
4. Pandas processes the retrieved data.
5. Dashboard displays important student metrics.
6. Users perform Add, View, Update, and Delete operations.
7. Analytics section presents insights through visualizations.

## 🎯 Project Objectives

- Simplify student record management.
- Maintain structured student information.
- Perform basic data analysis.
- Generate meaningful insights through visualizations.
- Understand Python and MySQL database integration.
- Build an interactive data-driven application.

## 🚀 Future Improvements

- Student login and authentication.
- Advanced search and filtering.
- Export reports in PDF and Excel formats.
- Power BI dashboard integration.
- Role-based access control.

## 👩‍💻 Author

**Pooja Kumari**

Aspiring Data Analyst

**Skills:** Python | Pandas | MySQL | Streamlit | Matplotlib | Excel | Power BI

---

⭐ If you find this project useful, don't forget to give this repository a star!
