#!/usr/bin/env python3
"""
Student Management System - Interactive Python Interface
========================================================
This application provides a user-friendly interface to interact with
the Student Management System database, demonstrating SQL operations
through a practical Python application.

Requirements: mysql-connector-python, tabulate
Install with: pip install mysql-connector-python tabulate
"""

import mysql.connector
from mysql.connector import Error
from tabulate import tabulate
import sys
from datetime import datetime, date
import re

class StudentManagementSystem:
    def __init__(self):
        self.connection = None
        self.cursor = None
        
    def connect_to_database(self, host='localhost', user='root', password='', database='student_management_system'):
        """Establish connection to MySQL database"""
        try:
            self.connection = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.connection.cursor()
            print("✅ Successfully connected to the database!")
            return True
        except Error as e:
            print(f"❌ Error connecting to database: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("🔌 Database connection closed.")
    
    def execute_query(self, query, params=None, fetch=True):
        """Execute SQL query with error handling"""
        try:
            self.cursor.execute(query, params or ())
            if fetch:
                return self.cursor.fetchall()
            else:
                self.connection.commit()
                return self.cursor.rowcount
        except Error as e:
            print(f"❌ Database error: {e}")
            return None
    
    def display_table(self, data, headers):
        """Display data in a formatted table"""
        if data:
            print(tabulate(data, headers=headers, tablefmt="grid"))
        else:
            print("📭 No data found.")
    
    def view_all_students(self):
        """Display all students with their information"""
        print("\n" + "="*60)
        print("👥 ALL STUDENTS")
        print("="*60)
        
        query = """
        SELECT 
            student_id,
            CONCAT(first_name, ' ', last_name) AS full_name,
            email,
            phone,
            date_of_birth,
            ROUND(gpa, 2) as gpa,
            status
        FROM students
        ORDER BY last_name, first_name
        """
        
        data = self.execute_query(query)
        headers = ["ID", "Full Name", "Email", "Phone", "Birth Date", "GPA", "Status"]
        self.display_table(data, headers)
    
    def view_student_courses(self, student_id=None):
        """Display courses for a specific student or all student-course relationships"""
        print("\n" + "="*80)
        print("📚 STUDENT COURSE ENROLLMENTS")
        print("="*80)
        
        if student_id:
            query = """
            SELECT 
                CONCAT(s.first_name, ' ', s.last_name) AS student_name,
                c.course_code,
                c.course_name,
                c.credits,
                d.department_name,
                e.status,
                e.enrollment_date
            FROM students s
            JOIN enrollments e ON s.student_id = e.student_id
            JOIN courses c ON e.course_id = c.course_id
            JOIN departments d ON c.department_id = d.department_id
            WHERE s.student_id = %s
            ORDER BY c.course_code
            """
            data = self.execute_query(query, (student_id,))
        else:
            query = """
            SELECT 
                CONCAT(s.first_name, ' ', s.last_name) AS student_name,
                c.course_code,
                c.course_name,
                d.department_name,
                e.status
            FROM students s
            JOIN enrollments e ON s.student_id = e.student_id
            JOIN courses c ON e.course_id = c.course_id
            JOIN departments d ON c.department_id = d.department_id
            ORDER BY s.last_name, c.course_code
            LIMIT 20
            """
            data = self.execute_query(query)
        
        headers = ["Student", "Course Code", "Course Name", "Credits", "Department", "Status", "Enrolled"] if student_id else ["Student", "Course Code", "Course Name", "Department", "Status"]
        self.display_table(data, headers)
    
    def view_course_statistics(self):
        """Display course enrollment statistics"""
        print("\n" + "="*80)
        print("📊 COURSE STATISTICS")
        print("="*80)
        
        query = """
        SELECT 
            c.course_code,
            c.course_name,
            d.department_name,
            c.max_enrollment,
            COUNT(e.student_id) as current_enrollment,
            (c.max_enrollment - COUNT(e.student_id)) as available_spots,
            ROUND(COUNT(e.student_id) / c.max_enrollment * 100, 1) as fill_percentage
        FROM courses c
        JOIN departments d ON c.department_id = d.department_id
        LEFT JOIN enrollments e ON c.course_id = e.course_id AND e.status = 'Enrolled'
        GROUP BY c.course_id, c.course_code, c.course_name, d.department_name, c.max_enrollment
        ORDER BY fill_percentage DESC
        """
        
        data = self.execute_query(query)
        headers = ["Course Code", "Course Name", "Department", "Max", "Current", "Available", "Fill %"]
        self.display_table(data, headers)
    
    def view_student_grades(self, student_id):
        """Display grades for a specific student"""
        print(f"\n" + "="*80)
        print(f"📝 GRADES FOR STUDENT ID: {student_id}")
        print("="*80)
        
        query = """
        SELECT 
            c.course_code,
            c.course_name,
            g.assignment_name,
            g.assignment_type,
            g.points_earned,
            g.points_possible,
            ROUND(g.points_earned / g.points_possible * 100, 1) as percentage,
            g.grade_date
        FROM students s
        JOIN enrollments e ON s.student_id = e.student_id
        JOIN courses c ON e.course_id = c.course_id
        JOIN grades g ON e.enrollment_id = g.enrollment_id
        WHERE s.student_id = %s
        ORDER BY c.course_code, g.grade_date
        """
        
        data = self.execute_query(query, (student_id,))
        headers = ["Course", "Course Name", "Assignment", "Type", "Earned", "Possible", "Percentage", "Date"]
        self.display_table(data, headers)
    
    def add_new_student(self):
        """Add a new student to the database"""
        print("\n" + "="*60)
        print("➕ ADD NEW STUDENT")
        print("="*60)
        
        try:
            first_name = input("First Name: ").strip()
            last_name = input("Last Name: ").strip()
            email = input("Email: ").strip()
            phone = input("Phone (optional): ").strip() or None
            birth_date = input("Date of Birth (YYYY-MM-DD): ").strip()
            
            # Validate email format
            if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
                print("❌ Invalid email format!")
                return
            
            # Validate date format
            try:
                datetime.strptime(birth_date, '%Y-%m-%d')
            except ValueError:
                print("❌ Invalid date format! Use YYYY-MM-DD")
                return
            
            query = """
            INSERT INTO students (first_name, last_name, email, phone, date_of_birth)
            VALUES (%s, %s, %s, %s, %s)
            """
            
            rows_affected = self.execute_query(query, (first_name, last_name, email, phone, birth_date), fetch=False)
            
            if rows_affected:
                print(f"✅ Successfully added student: {first_name} {last_name}")
            else:
                print("❌ Failed to add student")
                
        except KeyboardInterrupt:
            print("\n❌ Operation cancelled")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    def enroll_student_in_course(self):
        """Enroll a student in a course"""
        print("\n" + "="*60)
        print("📚 ENROLL STUDENT IN COURSE")
        print("="*60)
        
        try:
            # Show available students
            print("\nAvailable Students:")
            query = "SELECT student_id, CONCAT(first_name, ' ', last_name) as name FROM students WHERE status = 'Active'"
            students = self.execute_query(query)
            for student in students[:10]:  # Show first 10
                print(f"  {student[0]}: {student[1]}")
            
            student_id = int(input("\nEnter Student ID: "))
            
            # Show available courses
            print("\nAvailable Courses:")
            query = """
            SELECT c.course_id, c.course_code, c.course_name, 
                   (c.max_enrollment - COUNT(e.student_id)) as available_spots
            FROM courses c
            LEFT JOIN enrollments e ON c.course_id = e.course_id AND e.status = 'Enrolled'
            GROUP BY c.course_id
            HAVING available_spots > 0
            """
            courses = self.execute_query(query)
            for course in courses[:10]:  # Show first 10
                print(f"  {course[0]}: {course[1]} - {course[2]} (Available: {course[3]})")
            
            course_id = int(input("\nEnter Course ID: "))
            
            # Use the stored procedure to enroll
            query = "CALL EnrollStudent(%s, %s)"
            result = self.execute_query(query, (student_id, course_id))
            
            if result:
                print(f"✅ {result[0][0]}")
            
        except ValueError:
            print("❌ Please enter valid numeric IDs")
        except KeyboardInterrupt:
            print("\n❌ Operation cancelled")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    def search_students(self):
        """Search students by name or email"""
        print("\n" + "="*60)
        print("🔍 SEARCH STUDENTS")
        print("="*60)
        
        search_term = input("Enter search term (name or email): ").strip()
        
        if not search_term:
            print("❌ Please enter a search term")
            return
        
        query = """
        SELECT 
            student_id,
            CONCAT(first_name, ' ', last_name) AS full_name,
            email,
            phone,
            ROUND(gpa, 2) as gpa,
            status
        FROM students
        WHERE first_name LIKE %s 
           OR last_name LIKE %s 
           OR email LIKE %s
        ORDER BY last_name, first_name
        """
        
        search_pattern = f"%{search_term}%"
        data = self.execute_query(query, (search_pattern, search_pattern, search_pattern))
        headers = ["ID", "Full Name", "Email", "Phone", "GPA", "Status"]
        self.display_table(data, headers)
    
    def department_summary(self):
        """Display department summary with statistics"""
        print("\n" + "="*80)
        print("🏢 DEPARTMENT SUMMARY")
        print("="*80)
        
        query = """
        SELECT 
            d.department_name,
            d.department_head,
            d.building,
            COUNT(DISTINCT c.course_id) as total_courses,
            COUNT(DISTINCT e.student_id) as total_students,
            AVG(c.credits) as avg_credits,
            FORMAT(d.budget, 0) as budget
        FROM departments d
        LEFT JOIN courses c ON d.department_id = c.department_id
        LEFT JOIN enrollments e ON c.course_id = e.course_id AND e.status = 'Enrolled'
        GROUP BY d.department_id, d.department_name, d.department_head, d.building, d.budget
        ORDER BY total_students DESC
        """
        
        data = self.execute_query(query)
        headers = ["Department", "Head", "Building", "Courses", "Students", "Avg Credits", "Budget"]
        self.display_table(data, headers)
    
    def run_custom_query(self):
        """Allow user to run custom SQL queries"""
        print("\n" + "="*60)
        print("⚡ CUSTOM SQL QUERY")
        print("="*60)
        print("⚠️  Only SELECT queries are allowed for safety")
        
        query = input("\nEnter your SQL query: ").strip()
        
        if not query.upper().startswith('SELECT'):
            print("❌ Only SELECT queries are allowed!")
            return
        
        try:
            data = self.execute_query(query)
            if data:
                # Get column names from cursor description
                headers = [desc[0] for desc in self.cursor.description]
                self.display_table(data, headers)
            else:
                print("📭 Query executed but returned no results.")
        except Exception as e:
            print(f"❌ Query error: {e}")
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "="*60)
        print("🎓 STUDENT MANAGEMENT SYSTEM")
        print("="*60)
        print("1.  👥 View All Students")
        print("2.  📚 View Student Course Enrollments")
        print("3.  📊 View Course Statistics")
        print("4.  📝 View Student Grades")
        print("5.  ➕ Add New Student")
        print("6.  📚 Enroll Student in Course")
        print("7.  🔍 Search Students")
        print("8.  🏢 Department Summary")
        print("9.  ⚡ Run Custom SQL Query")
        print("10. ❓ Show Sample Queries")
        print("0.  🚪 Exit")
        print("="*60)
    
    def show_sample_queries(self):
        """Display sample SQL queries for educational purposes"""
        print("\n" + "="*80)
        print("📖 SAMPLE SQL QUERIES FOR LEARNING")
        print("="*80)
        
        samples = [
            ("Basic SELECT", "SELECT * FROM students WHERE gpa > 3.0;"),
            ("JOIN Example", "SELECT s.first_name, s.last_name, c.course_name FROM students s JOIN enrollments e ON s.student_id = e.student_id JOIN courses c ON e.course_id = c.course_id;"),
            ("Aggregate Function", "SELECT AVG(gpa) as average_gpa, COUNT(*) as total_students FROM students;"),
            ("GROUP BY", "SELECT status, COUNT(*) as count FROM students GROUP BY status;"),
            ("Subquery", "SELECT * FROM students WHERE gpa > (SELECT AVG(gpa) FROM students);"),
            ("Window Function", "SELECT first_name, last_name, gpa, RANK() OVER (ORDER BY gpa DESC) as rank FROM students;")
        ]
        
        for title, query in samples:
            print(f"\n🔹 {title}:")
            print(f"   {query}")
        
        print(f"\n💡 Try these queries using option 9 (Custom SQL Query)!")
    
    def run(self):
        """Main application loop"""
        print("🎓 Welcome to the Student Management System!")
        print("This system demonstrates SQL operations through a Python interface.")
        
        # Database connection
        host = input("Database host (default: localhost): ").strip() or 'localhost'
        user = input("Database user (default: root): ").strip() or 'root'
        password = input("Database password (press Enter if none): ").strip()
        
        if not self.connect_to_database(host, user, password):
            print("❌ Cannot proceed without database connection.")
            return
        
        try:
            while True:
                self.display_menu()
                choice = input("\nEnter your choice (0-10): ").strip()
                
                if choice == '0':
                    print("👋 Thank you for using the Student Management System!")
                    break
                elif choice == '1':
                    self.view_all_students()
                elif choice == '2':
                    student_id = input("Enter Student ID (or press Enter for all): ").strip()
                    if student_id.isdigit():
                        self.view_student_courses(int(student_id))
                    else:
                        self.view_student_courses()
                elif choice == '3':
                    self.view_course_statistics()
                elif choice == '4':
                    student_id = input("Enter Student ID: ").strip()
                    if student_id.isdigit():
                        self.view_student_grades(int(student_id))
                    else:
                        print("❌ Please enter a valid Student ID")
                elif choice == '5':
                    self.add_new_student()
                elif choice == '6':
                    self.enroll_student_in_course()
                elif choice == '7':
                    self.search_students()
                elif choice == '8':
                    self.department_summary()
                elif choice == '9':
                    self.run_custom_query()
                elif choice == '10':
                    self.show_sample_queries()
                else:
                    print("❌ Invalid choice! Please enter a number between 0-10.")
                
                input("\nPress Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Application interrupted by user.")
        finally:
            self.disconnect()

def main():
    """Main function to run the application"""
    app = StudentManagementSystem()
    app.run()

if __name__ == "__main__":
    main()
