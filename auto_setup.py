#!/usr/bin/env python3
"""
Automatic Setup Script for Student Management System
===================================================
Fully automated setup with default values
"""

import mysql.connector
from mysql.connector import Error
import subprocess
import sys

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"*** {title} ***")
    print("="*60)

def install_packages():
    """Install required Python packages"""
    print_header("Installing Python Packages")
    
    packages = ['mysql-connector-python', 'tabulate']
    
    for package in packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"[OK] {package} installed successfully!")
        except subprocess.CalledProcessError:
            print(f"[ERROR] Failed to install {package}")
            return False
    
    return True

def setup_database():
    """Set up the database with sample data"""
    print_header("Database Setup")
    
    # Use default connection values
    host = 'localhost'
    user = 'root'
    password = ''  # Empty password - common default
    
    print(f"Using connection: {user}@{host} (no password)")
    
    try:
        # Connect to MySQL
        print("Connecting to database...")
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        cursor = connection.cursor()
        print("[OK] Connected successfully!")
        
        # Create database
        print("Creating database...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS student_management_system")
        cursor.execute("USE student_management_system")
        print("[OK] Database created!")
        
        # Create tables
        print("Creating tables...")
        
        # Departments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS departments (
                department_id INT PRIMARY KEY AUTO_INCREMENT,
                department_name VARCHAR(100) NOT NULL,
                department_head VARCHAR(100),
                building VARCHAR(50),
                budget DECIMAL(12,2)
            )
        """)
        
        # Students table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INT PRIMARY KEY AUTO_INCREMENT,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                phone VARCHAR(15),
                date_of_birth DATE,
                enrollment_date DATE DEFAULT (CURRENT_DATE),
                gpa DECIMAL(3,2) DEFAULT 0.00,
                status ENUM('Active', 'Inactive', 'Graduated') DEFAULT 'Active'
            )
        """)
        
        # Courses table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                course_id INT PRIMARY KEY AUTO_INCREMENT,
                course_code VARCHAR(10) UNIQUE NOT NULL,
                course_name VARCHAR(150) NOT NULL,
                credits INT NOT NULL,
                department_id INT,
                instructor_name VARCHAR(100),
                max_enrollment INT DEFAULT 30,
                semester ENUM('Fall', 'Spring', 'Summer') NOT NULL,
                year YEAR NOT NULL,
                FOREIGN KEY (department_id) REFERENCES departments(department_id)
            )
        """)
        
        # Enrollments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS enrollments (
                enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
                student_id INT NOT NULL,
                course_id INT NOT NULL,
                enrollment_date DATE DEFAULT (CURRENT_DATE),
                status ENUM('Enrolled', 'Dropped', 'Completed') DEFAULT 'Enrolled',
                FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
                FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE,
                UNIQUE KEY unique_enrollment (student_id, course_id)
            )
        """)
        
        # Grades table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS grades (
                grade_id INT PRIMARY KEY AUTO_INCREMENT,
                enrollment_id INT NOT NULL,
                assignment_name VARCHAR(100) NOT NULL,
                points_earned DECIMAL(5,2) NOT NULL,
                points_possible DECIMAL(5,2) NOT NULL,
                grade_date DATE DEFAULT (CURRENT_DATE),
                assignment_type ENUM('Homework', 'Quiz', 'Midterm', 'Final', 'Project') NOT NULL,
                FOREIGN KEY (enrollment_id) REFERENCES enrollments(enrollment_id) ON DELETE CASCADE
            )
        """)
        
        print("[OK] Tables created!")
        
        # Insert sample data
        print("Inserting sample data...")
        
        # Clear existing data
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        cursor.execute("DELETE FROM grades")
        cursor.execute("DELETE FROM enrollments")
        cursor.execute("DELETE FROM courses")
        cursor.execute("DELETE FROM students")
        cursor.execute("DELETE FROM departments")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        # Insert departments
        departments_data = [
            ('Computer Science', 'Dr. Sarah Johnson', 'Tech Building A', 500000.00),
            ('Mathematics', 'Dr. Michael Chen', 'Science Hall', 350000.00),
            ('Business Administration', 'Dr. Emily Rodriguez', 'Business Center', 450000.00),
            ('Engineering', 'Dr. David Thompson', 'Engineering Complex', 750000.00)
        ]
        
        cursor.executemany(
            "INSERT INTO departments (department_name, department_head, building, budget) VALUES (%s, %s, %s, %s)",
            departments_data
        )
        print("[OK] Inserted departments")
        
        # Get the actual department IDs after insertion
        cursor.execute("SELECT department_id, department_name FROM departments ORDER BY department_id")
        dept_results = cursor.fetchall()
        dept_ids = {name: id for id, name in dept_results}
        
        # Insert courses using actual department IDs
        courses_data = [
            ('CS101', 'Introduction to Programming', 3, dept_ids['Computer Science'], 'Prof. Alice Cooper', 25, 'Fall', 2024),
            ('CS201', 'Data Structures and Algorithms', 4, dept_ids['Computer Science'], 'Prof. Bob Martinez', 20, 'Spring', 2024),
            ('CS301', 'Database Systems', 3, dept_ids['Computer Science'], 'Prof. Carol Davis', 22, 'Fall', 2024),
            ('MATH101', 'Calculus I', 4, dept_ids['Mathematics'], 'Prof. Emma Thompson', 30, 'Fall', 2024),
            ('MATH201', 'Linear Algebra', 3, dept_ids['Mathematics'], 'Prof. Frank Wilson', 25, 'Spring', 2024),
            ('BUS101', 'Introduction to Business', 3, dept_ids['Business Administration'], 'Prof. Henry Brown', 35, 'Fall', 2024)
        ]
        
        cursor.executemany(
            "INSERT INTO courses (course_code, course_name, credits, department_id, instructor_name, max_enrollment, semester, year) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            courses_data
        )
        print("[OK] Inserted courses")
        
        # Insert students
        students_data = [
            ('John', 'Smith', 'john.smith@email.com', '555-0101', '2002-03-15', '2023-08-20', 'Active'),
            ('Emma', 'Johnson', 'emma.johnson@email.com', '555-0102', '2001-07-22', '2023-08-20', 'Active'),
            ('Michael', 'Brown', 'michael.brown@email.com', '555-0103', '2002-11-08', '2023-08-20', 'Active'),
            ('Sarah', 'Davis', 'sarah.davis@email.com', '555-0104', '2001-12-03', '2023-08-20', 'Active'),
            ('James', 'Wilson', 'james.wilson@email.com', '555-0105', '2002-05-17', '2023-08-20', 'Active'),
            ('Jessica', 'Miller', 'jessica.miller@email.com', '555-0106', '2001-09-25', '2023-08-20', 'Active'),
            ('David', 'Garcia', 'david.garcia@email.com', '555-0107', '2002-01-12', '2023-08-20', 'Active'),
            ('Ashley', 'Rodriguez', 'ashley.rodriguez@email.com', '555-0108', '2001-04-30', '2023-08-20', 'Active')
        ]
        
        cursor.executemany(
            "INSERT INTO students (first_name, last_name, email, phone, date_of_birth, enrollment_date, status) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            students_data
        )
        print("[OK] Inserted students")
        
        # Get actual student and course IDs
        cursor.execute("SELECT student_id, first_name FROM students ORDER BY student_id")
        student_results = cursor.fetchall()
        student_ids = {name: id for id, name in student_results}
        
        cursor.execute("SELECT course_id, course_code FROM courses ORDER BY course_id")
        course_results = cursor.fetchall()
        course_ids = {code: id for id, code in course_results}
        
        # Insert enrollments using actual IDs
        enrollments_data = [
            (student_ids['John'], course_ids['CS101'], '2023-08-25', 'Enrolled'),
            (student_ids['John'], course_ids['MATH101'], '2023-08-25', 'Enrolled'),
            (student_ids['Emma'], course_ids['CS101'], '2023-08-25', 'Enrolled'),
            (student_ids['Emma'], course_ids['CS201'], '2023-08-25', 'Enrolled'),
            (student_ids['Michael'], course_ids['CS301'], '2023-08-25', 'Enrolled'),
            (student_ids['Sarah'], course_ids['CS101'], '2023-08-25', 'Completed'),
            (student_ids['James'], course_ids['BUS101'], '2023-08-25', 'Enrolled'),
            (student_ids['Jessica'], course_ids['BUS101'], '2023-08-25', 'Enrolled'),
            (student_ids['David'], course_ids['CS101'], '2023-08-25', 'Enrolled'),
            (student_ids['Ashley'], course_ids['BUS101'], '2023-08-25', 'Enrolled')
        ]
        
        cursor.executemany(
            "INSERT INTO enrollments (student_id, course_id, enrollment_date, status) VALUES (%s, %s, %s, %s)",
            enrollments_data
        )
        print("[OK] Inserted enrollments")
        
        # Get actual enrollment IDs for grades
        cursor.execute("""
            SELECT e.enrollment_id, s.first_name, c.course_code 
            FROM enrollments e 
            JOIN students s ON e.student_id = s.student_id 
            JOIN courses c ON e.course_id = c.course_id
        """)
        enrollment_results = cursor.fetchall()
        
        # Find specific enrollments for grades
        sarah_cs101 = None
        john_cs101 = None
        emma_cs101 = None
        
        for enroll_id, student_name, course_code in enrollment_results:
            if student_name == 'Sarah' and course_code == 'CS101':
                sarah_cs101 = enroll_id
            elif student_name == 'John' and course_code == 'CS101':
                john_cs101 = enroll_id
            elif student_name == 'Emma' and course_code == 'CS101':
                emma_cs101 = enroll_id
        
        # Insert sample grades using actual enrollment IDs
        grades_data = []
        if sarah_cs101:
            grades_data.extend([
                (sarah_cs101, 'Programming Assignment 1', 85.00, 100.00, '2023-09-15', 'Homework'),
                (sarah_cs101, 'Quiz 1', 92.00, 100.00, '2023-09-22', 'Quiz'),
                (sarah_cs101, 'Final Exam', 90.00, 100.00, '2023-12-15', 'Final')
            ])
        if john_cs101:
            grades_data.extend([
                (john_cs101, 'Programming Assignment 1', 78.00, 100.00, '2023-09-15', 'Homework'),
                (john_cs101, 'Quiz 1', 85.00, 100.00, '2023-09-22', 'Quiz')
            ])
        if emma_cs101:
            grades_data.extend([
                (emma_cs101, 'Programming Assignment 1', 95.00, 100.00, '2023-09-15', 'Homework'),
                (emma_cs101, 'Quiz 1', 98.00, 100.00, '2023-09-22', 'Quiz')
            ])
        
        if grades_data:
            cursor.executemany(
                "INSERT INTO grades (enrollment_id, assignment_name, points_earned, points_possible, grade_date, assignment_type) VALUES (%s, %s, %s, %s, %s, %s)",
                grades_data
            )
            print("[OK] Inserted grades")
        else:
            print("[OK] Skipped grades (no matching enrollments)")
        
        # Create a simple view
        cursor.execute("""
            CREATE OR REPLACE VIEW student_summary AS
            SELECT 
                s.student_id,
                CONCAT(s.first_name, ' ', s.last_name) AS student_name,
                s.email,
                s.status,
                COUNT(e.course_id) as enrolled_courses
            FROM students s
            LEFT JOIN enrollments e ON s.student_id = e.student_id
            GROUP BY s.student_id, s.first_name, s.last_name, s.email, s.status
        """)
        print("[OK] Created view")
        
        connection.commit()
        cursor.close()
        connection.close()
        
        print_header("Setup Complete!")
        print("[OK] Database: student_management_system")
        print("[OK] Tables: departments, students, courses, enrollments, grades")
        print("[OK] Sample data: 8 students, 6 courses, 10 enrollments, 7 grades")
        print("[OK] Views: student_summary")
        print("\nNext steps:")
        print("1. Test the setup: python student_management_app.py")
        print("2. View demonstrations: python demo_script.py")
        print("3. Check README.md for full documentation")
        
        return True
        
    except Error as e:
        print(f"[ERROR] Database error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure MySQL/MariaDB is running")
        print("2. Check if root user has no password (common default)")
        print("3. Try: mysql -u root -p (and press Enter for password)")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

def main():
    """Main setup function"""
    print("*** Student Management System - Automatic Setup ***")
    print("This will automatically set up the complete database system.")
    print("Using default connection: root@localhost (no password)")
    
    # Install packages
    print("Step 1: Installing Python packages...")
    if not install_packages():
        print("[ERROR] Package installation failed.")
        return
    
    # Setup database
    print("\nStep 2: Setting up database...")
    if setup_database():
        print("\n*** SETUP COMPLETED SUCCESSFULLY! ***")
        print("Your SQL project is ready to use!")
    else:
        print("\n[ERROR] Setup failed. Check the troubleshooting tips above.")

if __name__ == "__main__":
    main()
