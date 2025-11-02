#!/usr/bin/env python3
"""
SQL Concepts Demonstration Script
=================================
This script demonstrates various SQL concepts using the Student Management System
database. Perfect for showing your teacher how different SQL operations work!

Run this script to see SQL concepts in action with explanations.
"""

import mysql.connector
from mysql.connector import Error
from tabulate import tabulate
import time

class SQLDemonstration:
    def __init__(self):
        self.connection = None
        self.cursor = None
        
    def connect_to_database(self, host='localhost', user='root', password='', database='student_management_system'):
        """Connect to the database"""
        try:
            self.connection = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.connection.cursor()
            return True
        except Error as e:
            print(f"❌ Error connecting to database: {e}")
            return False
    
    def execute_and_display(self, query, title, explanation, params=None):
        """Execute query and display results with explanation"""
        print("\n" + "="*80)
        print(f"📚 {title}")
        print("="*80)
        print(f"💡 {explanation}")
        print(f"\n🔍 SQL Query:")
        print(f"   {query}")
        print("\n📊 Results:")
        
        try:
            self.cursor.execute(query, params or ())
            results = self.cursor.fetchall()
            
            if results:
                # Get column names
                headers = [desc[0] for desc in self.cursor.description]
                print(tabulate(results, headers=headers, tablefmt="grid"))
            else:
                print("   No results returned.")
                
        except Error as e:
            print(f"❌ Error: {e}")
        
        input("\n⏸️  Press Enter to continue to next demonstration...")
    
    def demonstrate_basic_select(self):
        """Demonstrate basic SELECT operations"""
        queries = [
            (
                "SELECT first_name, last_name, email FROM students LIMIT 5",
                "Basic SELECT with Column Selection",
                "This shows how to select specific columns from a table. We're getting the first name, last name, and email of the first 5 students."
            ),
            (
                "SELECT * FROM students WHERE gpa > 3.0 ORDER BY gpa DESC",
                "SELECT with WHERE Clause and ORDER BY",
                "This demonstrates filtering data with WHERE (students with GPA > 3.0) and sorting with ORDER BY (highest GPA first)."
            ),
            (
                "SELECT status, COUNT(*) as student_count FROM students GROUP BY status",
                "GROUP BY with COUNT Function",
                "This shows how to group data and count records. We're counting how many students are in each status category."
            )
        ]
        
        for query, title, explanation in queries:
            self.execute_and_display(query, title, explanation)
    
    def demonstrate_joins(self):
        """Demonstrate different types of JOINs"""
        queries = [
            (
                """SELECT s.first_name, s.last_name, c.course_code, c.course_name 
                   FROM students s 
                   INNER JOIN enrollments e ON s.student_id = e.student_id 
                   INNER JOIN courses c ON e.course_id = c.course_id 
                   LIMIT 10""",
                "INNER JOIN - Students and Their Courses",
                "INNER JOIN returns only records that have matching values in both tables. This shows students who are enrolled in courses."
            ),
            (
                """SELECT s.first_name, s.last_name, c.course_code, c.course_name 
                   FROM students s 
                   LEFT JOIN enrollments e ON s.student_id = e.student_id 
                   LEFT JOIN courses c ON e.course_id = c.course_id 
                   LIMIT 10""",
                "LEFT JOIN - All Students (Even Without Courses)",
                "LEFT JOIN returns all records from the left table (students) even if there are no matches in the right table (enrollments)."
            ),
            (
                """SELECT s.first_name, s.last_name, c.course_name, d.department_name 
                   FROM students s 
                   JOIN enrollments e ON s.student_id = e.student_id 
                   JOIN courses c ON e.course_id = c.course_id 
                   JOIN departments d ON c.department_id = d.department_id 
                   LIMIT 8""",
                "Multiple JOINs - Students, Courses, and Departments",
                "This demonstrates joining multiple tables to get comprehensive information spanning across different entities."
            )
        ]
        
        for query, title, explanation in queries:
            self.execute_and_display(query, title, explanation)
    
    def demonstrate_aggregate_functions(self):
        """Demonstrate aggregate functions"""
        queries = [
            (
                "SELECT COUNT(*) as total_students, AVG(gpa) as average_gpa, MAX(gpa) as highest_gpa, MIN(gpa) as lowest_gpa FROM students WHERE gpa > 0",
                "Aggregate Functions - COUNT, AVG, MAX, MIN",
                "Aggregate functions perform calculations on multiple rows. COUNT counts rows, AVG calculates average, MAX finds maximum, MIN finds minimum."
            ),
            (
                """SELECT d.department_name, COUNT(c.course_id) as total_courses, AVG(c.credits) as avg_credits 
                   FROM departments d 
                   LEFT JOIN courses c ON d.department_id = c.department_id 
                   GROUP BY d.department_name""",
                "GROUP BY with Multiple Aggregates",
                "This groups courses by department and calculates statistics for each department."
            ),
            (
                """SELECT c.course_code, c.course_name, COUNT(e.student_id) as enrolled_students 
                   FROM courses c 
                   LEFT JOIN enrollments e ON c.course_id = e.course_id AND e.status = 'Enrolled' 
                   GROUP BY c.course_id, c.course_code, c.course_name 
                   HAVING COUNT(e.student_id) > 2""",
                "HAVING Clause - Filtering Groups",
                "HAVING is like WHERE but for groups. This shows only courses with more than 2 enrolled students."
            )
        ]
        
        for query, title, explanation in queries:
            self.execute_and_display(query, title, explanation)
    
    def demonstrate_subqueries(self):
        """Demonstrate subqueries"""
        queries = [
            (
                """SELECT first_name, last_name, gpa 
                   FROM students 
                   WHERE gpa > (SELECT AVG(gpa) FROM students WHERE gpa > 0)""",
                "Subquery in WHERE Clause",
                "A subquery is a query inside another query. This finds students with above-average GPA."
            ),
            (
                """SELECT first_name, last_name 
                   FROM students 
                   WHERE student_id IN (
                       SELECT DISTINCT e.student_id 
                       FROM enrollments e 
                       JOIN courses c ON e.course_id = c.course_id 
                       WHERE c.department_id = 1
                   )""",
                "Subquery with IN Operator",
                "This finds students who are enrolled in Computer Science courses (department_id = 1)."
            )
        ]
        
        for query, title, explanation in queries:
            self.execute_and_display(query, title, explanation)
    
    def demonstrate_advanced_features(self):
        """Demonstrate advanced SQL features"""
        queries = [
            (
                """SELECT first_name, last_name, gpa,
                   CASE 
                       WHEN gpa >= 3.7 THEN 'Excellent'
                       WHEN gpa >= 3.0 THEN 'Good'
                       WHEN gpa >= 2.0 THEN 'Satisfactory'
                       WHEN gpa > 0 THEN 'Needs Improvement'
                       ELSE 'No GPA'
                   END as performance_category
                   FROM students""",
                "CASE Statement - Conditional Logic",
                "CASE statements allow conditional logic in SQL. This categorizes students based on their GPA."
            ),
            (
                """SELECT first_name, last_name, gpa,
                   RANK() OVER (ORDER BY gpa DESC) as gpa_rank
                   FROM students 
                   WHERE gpa > 0""",
                "Window Function - RANK()",
                "Window functions perform calculations across related rows. RANK() assigns ranks based on GPA."
            ),
            (
                """SELECT 
                   CONCAT(first_name, ' ', last_name) as full_name,
                   UPPER(email) as email_upper,
                   TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) as age
                   FROM students 
                   LIMIT 5""",
                "String and Date Functions",
                "SQL has many built-in functions. CONCAT joins strings, UPPER converts to uppercase, TIMESTAMPDIFF calculates age."
            )
        ]
        
        for query, title, explanation in queries:
            self.execute_and_display(query, title, explanation)
    
    def demonstrate_views_and_procedures(self):
        """Demonstrate views and stored procedures"""
        queries = [
            (
                "SELECT * FROM student_course_summary LIMIT 10",
                "Using a VIEW",
                "Views are saved queries that act like virtual tables. This view combines student and course information."
            ),
            (
                "SELECT * FROM course_statistics ORDER BY average_grade DESC LIMIT 5",
                "Complex VIEW with Statistics",
                "This view shows course statistics including enrollment and average grades."
            )
        ]
        
        for query, title, explanation in queries:
            self.execute_and_display(query, title, explanation)
        
        # Demonstrate stored procedure
        print("\n" + "="*80)
        print("📚 Stored Procedure Demonstration")
        print("="*80)
        print("💡 Stored procedures are reusable SQL code blocks. Let's calculate a student's GPA.")
        print("\n🔍 SQL Command:")
        print("   CALL CalculateStudentGPA(4);")
        print("\n📊 Results:")
        
        try:
            self.cursor.execute("CALL CalculateStudentGPA(4)")
            results = self.cursor.fetchall()
            if results:
                print(f"   {results[0][0]}")
        except Error as e:
            print(f"❌ Error: {e}")
        
        input("\n⏸️  Press Enter to continue...")
    
    def demonstrate_data_modification(self):
        """Demonstrate INSERT, UPDATE, DELETE operations"""
        print("\n" + "="*80)
        print("📚 Data Modification Operations (INSERT, UPDATE, DELETE)")
        print("="*80)
        print("💡 These operations modify data in the database. We'll demonstrate with safe examples.")
        
        # INSERT demonstration
        print("\n🔍 INSERT Example:")
        insert_query = """INSERT INTO students (first_name, last_name, email, date_of_birth, status) 
                         VALUES ('Demo', 'Student', 'demo.student@email.com', '2002-01-01', 'Active')"""
        print(f"   {insert_query}")
        
        try:
            self.cursor.execute(insert_query)
            self.connection.commit()
            print("✅ Demo student inserted successfully!")
            
            # Show the inserted student
            self.cursor.execute("SELECT * FROM students WHERE email = 'demo.student@email.com'")
            result = self.cursor.fetchone()
            if result:
                headers = [desc[0] for desc in self.cursor.description]
                print(tabulate([result], headers=headers, tablefmt="grid"))
            
        except Error as e:
            print(f"❌ Insert Error: {e}")
        
        input("\n⏸️  Press Enter to continue...")
        
        # UPDATE demonstration
        print("\n🔍 UPDATE Example:")
        update_query = "UPDATE students SET phone = '555-DEMO' WHERE email = 'demo.student@email.com'"
        print(f"   {update_query}")
        
        try:
            self.cursor.execute(update_query)
            self.connection.commit()
            print("✅ Demo student updated successfully!")
            
            # Show the updated student
            self.cursor.execute("SELECT * FROM students WHERE email = 'demo.student@email.com'")
            result = self.cursor.fetchone()
            if result:
                headers = [desc[0] for desc in self.cursor.description]
                print(tabulate([result], headers=headers, tablefmt="grid"))
                
        except Error as e:
            print(f"❌ Update Error: {e}")
        
        input("\n⏸️  Press Enter to continue...")
        
        # DELETE demonstration
        print("\n🔍 DELETE Example:")
        delete_query = "DELETE FROM students WHERE email = 'demo.student@email.com'"
        print(f"   {delete_query}")
        
        try:
            self.cursor.execute(delete_query)
            self.connection.commit()
            print("✅ Demo student deleted successfully!")
            print("🗑️  The demo student has been removed from the database.")
            
        except Error as e:
            print(f"❌ Delete Error: {e}")
        
        input("\n⏸️  Press Enter to continue...")
    
    def run_demonstration(self):
        """Run the complete SQL demonstration"""
        print("🎓 Welcome to the SQL Concepts Demonstration!")
        print("This script will show you various SQL operations in action.")
        print("Perfect for understanding how SQL works with real data!")
        
        # Database connection
        host = input("Database host (default: localhost): ").strip() or 'localhost'
        user = input("Database user (default: root): ").strip() or 'root'
        password = input("Database password (press Enter if none): ").strip()
        
        if not self.connect_to_database(host, user, password):
            print("❌ Cannot proceed without database connection.")
            return
        
        try:
            print("\n🚀 Starting SQL Demonstration...")
            input("Press Enter to begin...")
            
            # Run demonstrations in order
            self.demonstrate_basic_select()
            self.demonstrate_joins()
            self.demonstrate_aggregate_functions()
            self.demonstrate_subqueries()
            self.demonstrate_advanced_features()
            self.demonstrate_views_and_procedures()
            self.demonstrate_data_modification()
            
            print("\n" + "="*80)
            print("🎉 SQL Demonstration Complete!")
            print("="*80)
            print("You've seen examples of:")
            print("✅ Basic SELECT operations")
            print("✅ Different types of JOINs")
            print("✅ Aggregate functions and GROUP BY")
            print("✅ Subqueries")
            print("✅ Advanced features (CASE, Window functions)")
            print("✅ Views and Stored Procedures")
            print("✅ Data modification (INSERT, UPDATE, DELETE)")
            print("\n💡 These concepts form the foundation of SQL database operations!")
            
        except KeyboardInterrupt:
            print("\n\n👋 Demonstration interrupted by user.")
        finally:
            if self.connection and self.connection.is_connected():
                self.cursor.close()
                self.connection.close()

def main():
    """Main function"""
    demo = SQLDemonstration()
    demo.run_demonstration()

if __name__ == "__main__":
    main()
