-- ===============================================
-- SAMPLE DATA FOR STUDENT MANAGEMENT SYSTEM
-- ===============================================
-- This script populates the database with realistic sample data
-- to demonstrate SQL operations and relationships

USE student_management_system;

-- ===============================================
-- INSERT DEPARTMENTS
-- ===============================================

INSERT INTO departments (department_name, department_head, building, budget) VALUES
('Computer Science', 'Dr. Sarah Johnson', 'Tech Building A', 500000.00),
('Mathematics', 'Dr. Michael Chen', 'Science Hall', 350000.00),
('Business Administration', 'Dr. Emily Rodriguez', 'Business Center', 450000.00),
('Engineering', 'Dr. David Thompson', 'Engineering Complex', 750000.00),
('Liberal Arts', 'Dr. Jennifer Wilson', 'Humanities Building', 300000.00);

-- ===============================================
-- INSERT COURSES
-- ===============================================

INSERT INTO courses (course_code, course_name, credits, department_id, instructor_name, max_enrollment, semester, year) VALUES
-- Computer Science Courses
('CS101', 'Introduction to Programming', 3, 1, 'Prof. Alice Cooper', 25, 'Fall', 2024),
('CS201', 'Data Structures and Algorithms', 4, 1, 'Prof. Bob Martinez', 20, 'Spring', 2024),
('CS301', 'Database Systems', 3, 1, 'Prof. Carol Davis', 22, 'Fall', 2024),
('CS401', 'Software Engineering', 4, 1, 'Prof. Daniel Kim', 18, 'Spring', 2024),

-- Mathematics Courses
('MATH101', 'Calculus I', 4, 2, 'Prof. Emma Thompson', 30, 'Fall', 2024),
('MATH201', 'Linear Algebra', 3, 2, 'Prof. Frank Wilson', 25, 'Spring', 2024),
('MATH301', 'Statistics', 3, 2, 'Prof. Grace Lee', 28, 'Fall', 2024),

-- Business Courses
('BUS101', 'Introduction to Business', 3, 3, 'Prof. Henry Brown', 35, 'Fall', 2024),
('BUS201', 'Marketing Fundamentals', 3, 3, 'Prof. Iris Garcia', 30, 'Spring', 2024),
('BUS301', 'Financial Management', 4, 3, 'Prof. Jack Taylor', 25, 'Fall', 2024),

-- Engineering Courses
('ENG101', 'Engineering Fundamentals', 3, 4, 'Prof. Karen White', 20, 'Fall', 2024),
('ENG201', 'Circuit Analysis', 4, 4, 'Prof. Luis Rodriguez', 18, 'Spring', 2024),

-- Liberal Arts Courses
('ENG101LA', 'English Composition', 3, 5, 'Prof. Mary Johnson', 25, 'Fall', 2024),
('HIST101', 'World History', 3, 5, 'Prof. Nathan Davis', 30, 'Spring', 2024);

-- ===============================================
-- INSERT STUDENTS
-- ===============================================

INSERT INTO students (first_name, last_name, email, phone, date_of_birth, enrollment_date, status) VALUES
('John', 'Smith', 'john.smith@email.com', '555-0101', '2002-03-15', '2023-08-20', 'Active'),
('Emma', 'Johnson', 'emma.johnson@email.com', '555-0102', '2001-07-22', '2023-08-20', 'Active'),
('Michael', 'Brown', 'michael.brown@email.com', '555-0103', '2002-11-08', '2023-08-20', 'Active'),
('Sarah', 'Davis', 'sarah.davis@email.com', '555-0104', '2001-12-03', '2023-08-20', 'Active'),
('James', 'Wilson', 'james.wilson@email.com', '555-0105', '2002-05-17', '2023-08-20', 'Active'),
('Jessica', 'Miller', 'jessica.miller@email.com', '555-0106', '2001-09-25', '2023-08-20', 'Active'),
('David', 'Garcia', 'david.garcia@email.com', '555-0107', '2002-01-12', '2023-08-20', 'Active'),
('Ashley', 'Rodriguez', 'ashley.rodriguez@email.com', '555-0108', '2001-04-30', '2023-08-20', 'Active'),
('Christopher', 'Martinez', 'chris.martinez@email.com', '555-0109', '2002-08-14', '2023-08-20', 'Active'),
('Amanda', 'Anderson', 'amanda.anderson@email.com', '555-0110', '2001-10-07', '2023-08-20', 'Active'),
('Ryan', 'Taylor', 'ryan.taylor@email.com', '555-0111', '2002-02-28', '2023-08-20', 'Active'),
('Lauren', 'Thomas', 'lauren.thomas@email.com', '555-0112', '2001-06-19', '2023-08-20', 'Active'),
('Kevin', 'Jackson', 'kevin.jackson@email.com', '555-0113', '2002-09-11', '2023-08-20', 'Active'),
('Megan', 'White', 'megan.white@email.com', '555-0114', '2001-11-26', '2023-08-20', 'Active'),
('Brandon', 'Harris', 'brandon.harris@email.com', '555-0115', '2002-04-05', '2023-08-20', 'Active');

-- ===============================================
-- INSERT ENROLLMENTS
-- ===============================================

-- Enroll students in various courses to create realistic scenarios
INSERT INTO enrollments (student_id, course_id, enrollment_date, status) VALUES
-- John Smith enrollments
(1, 1, '2023-08-25', 'Enrolled'),  -- CS101
(1, 5, '2023-08-25', 'Enrolled'),  -- MATH101
(1, 8, '2023-08-25', 'Enrolled'),  -- BUS101

-- Emma Johnson enrollments
(2, 1, '2023-08-25', 'Enrolled'),  -- CS101
(2, 2, '2023-08-25', 'Enrolled'),  -- CS201
(2, 5, '2023-08-25', 'Enrolled'),  -- MATH101
(2, 7, '2023-08-25', 'Enrolled'),  -- MATH301

-- Michael Brown enrollments
(3, 3, '2023-08-25', 'Enrolled'),  -- CS301
(3, 6, '2023-08-25', 'Enrolled'),  -- MATH201
(3, 10, '2023-08-25', 'Enrolled'), -- BUS301

-- Sarah Davis enrollments
(4, 1, '2023-08-25', 'Completed'), -- CS101 (completed)
(4, 2, '2023-08-25', 'Enrolled'),  -- CS201
(4, 5, '2023-08-25', 'Completed'), -- MATH101 (completed)

-- James Wilson enrollments
(5, 11, '2023-08-25', 'Enrolled'), -- ENG101
(5, 12, '2023-08-25', 'Enrolled'), -- ENG201
(5, 5, '2023-08-25', 'Enrolled'),  -- MATH101

-- Jessica Miller enrollments
(6, 8, '2023-08-25', 'Enrolled'),  -- BUS101
(6, 9, '2023-08-25', 'Enrolled'),  -- BUS201
(6, 13, '2023-08-25', 'Enrolled'), -- ENG101LA

-- David Garcia enrollments
(7, 1, '2023-08-25', 'Enrolled'),  -- CS101
(7, 3, '2023-08-25', 'Enrolled'),  -- CS301
(7, 7, '2023-08-25', 'Enrolled'),  -- MATH301

-- Ashley Rodriguez enrollments
(8, 13, '2023-08-25', 'Enrolled'), -- ENG101LA
(8, 14, '2023-08-25', 'Enrolled'), -- HIST101
(8, 8, '2023-08-25', 'Enrolled'),  -- BUS101

-- Christopher Martinez enrollments
(9, 2, '2023-08-25', 'Enrolled'),  -- CS201
(9, 4, '2023-08-25', 'Enrolled'),  -- CS401
(9, 6, '2023-08-25', 'Enrolled'),  -- MATH201

-- Amanda Anderson enrollments
(10, 9, '2023-08-25', 'Enrolled'), -- BUS201
(10, 10, '2023-08-25', 'Enrolled'), -- BUS301
(10, 7, '2023-08-25', 'Enrolled'), -- MATH301

-- Additional enrollments for remaining students
(11, 1, '2023-08-25', 'Enrolled'), -- Ryan - CS101
(11, 5, '2023-08-25', 'Enrolled'), -- Ryan - MATH101
(12, 8, '2023-08-25', 'Enrolled'), -- Lauren - BUS101
(12, 13, '2023-08-25', 'Enrolled'), -- Lauren - ENG101LA
(13, 11, '2023-08-25', 'Enrolled'), -- Kevin - ENG101
(13, 12, '2023-08-25', 'Enrolled'), -- Kevin - ENG201
(14, 3, '2023-08-25', 'Enrolled'), -- Megan - CS301
(14, 7, '2023-08-25', 'Enrolled'), -- Megan - MATH301
(15, 9, '2023-08-25', 'Enrolled'), -- Brandon - BUS201
(15, 10, '2023-08-25', 'Enrolled'); -- Brandon - BUS301

-- ===============================================
-- INSERT GRADES
-- ===============================================

-- Insert grades for completed and ongoing courses
INSERT INTO grades (enrollment_id, assignment_name, points_earned, points_possible, grade_date, assignment_type) VALUES
-- Grades for Sarah Davis (student_id = 4) - CS101 (completed)
(4, 'Programming Assignment 1', 85.00, 100.00, '2023-09-15', 'Homework'),
(4, 'Quiz 1', 92.00, 100.00, '2023-09-22', 'Quiz'),
(4, 'Midterm Exam', 88.00, 100.00, '2023-10-15', 'Midterm'),
(4, 'Programming Project', 95.00, 100.00, '2023-11-10', 'Project'),
(4, 'Final Exam', 90.00, 100.00, '2023-12-15', 'Final'),

-- Grades for Sarah Davis - MATH101 (completed)
(5, 'Homework 1', 78.00, 100.00, '2023-09-10', 'Homework'),
(5, 'Quiz 1', 85.00, 100.00, '2023-09-20', 'Quiz'),
(5, 'Midterm Exam', 82.00, 100.00, '2023-10-12', 'Midterm'),
(5, 'Homework 2', 88.00, 100.00, '2023-11-05', 'Homework'),
(5, 'Final Exam', 86.00, 100.00, '2023-12-12', 'Final'),

-- Grades for John Smith - CS101 (ongoing)
(1, 'Programming Assignment 1', 78.00, 100.00, '2023-09-15', 'Homework'),
(1, 'Quiz 1', 85.00, 100.00, '2023-09-22', 'Quiz'),
(1, 'Midterm Exam', 82.00, 100.00, '2023-10-15', 'Midterm'),

-- Grades for Emma Johnson - CS101 (ongoing)
(2, 'Programming Assignment 1', 95.00, 100.00, '2023-09-15', 'Homework'),
(2, 'Quiz 1', 98.00, 100.00, '2023-09-22', 'Quiz'),
(2, 'Midterm Exam', 94.00, 100.00, '2023-10-15', 'Midterm'),

-- Grades for Emma Johnson - CS201 (ongoing)
(3, 'Data Structure Assignment', 88.00, 100.00, '2023-09-20', 'Homework'),
(3, 'Algorithm Quiz', 91.00, 100.00, '2023-09-28', 'Quiz'),

-- More grades for various students and courses
(6, 'Database Design Project', 92.00, 100.00, '2023-10-01', 'Project'),
(6, 'SQL Quiz', 87.00, 100.00, '2023-10-08', 'Quiz'),

(7, 'Calculus Problem Set 1', 75.00, 100.00, '2023-09-12', 'Homework'),
(7, 'Calculus Quiz 1', 80.00, 100.00, '2023-09-19', 'Quiz'),

(8, 'Linear Algebra Homework', 89.00, 100.00, '2023-09-25', 'Homework'),

(9, 'Statistics Project', 93.00, 100.00, '2023-10-05', 'Project'),
(9, 'Statistics Midterm', 87.00, 100.00, '2023-10-20', 'Midterm');

-- ===============================================
-- INSERT ATTENDANCE RECORDS
-- ===============================================

-- Sample attendance records for demonstration
INSERT INTO attendance (enrollment_id, attendance_date, status, notes) VALUES
-- John Smith - CS101 attendance
(1, '2023-09-01', 'Present', NULL),
(1, '2023-09-03', 'Present', NULL),
(1, '2023-09-05', 'Late', 'Arrived 10 minutes late'),
(1, '2023-09-08', 'Present', NULL),
(1, '2023-09-10', 'Absent', 'Sick'),

-- Emma Johnson - CS101 attendance
(2, '2023-09-01', 'Present', NULL),
(2, '2023-09-03', 'Present', NULL),
(2, '2023-09-05', 'Present', NULL),
(2, '2023-09-08', 'Present', NULL),
(2, '2023-09-10', 'Present', NULL),

-- Sarah Davis - CS201 attendance
(6, '2023-09-02', 'Present', NULL),
(6, '2023-09-04', 'Present', NULL),
(6, '2023-09-06', 'Excused', 'Medical appointment'),
(6, '2023-09-09', 'Present', NULL),
(6, '2023-09-11', 'Present', NULL);

-- ===============================================
-- UPDATE STUDENT GPAs BASED ON COMPLETED COURSES
-- ===============================================

-- Calculate GPA for Sarah Davis who has completed courses
CALL CalculateStudentGPA(4);

-- ===============================================
-- SUCCESS MESSAGE
-- ===============================================

SELECT 'Sample data inserted successfully! Database is ready for demonstration.' AS status;

-- Display summary of inserted data
SELECT 'DATA SUMMARY' AS info;
SELECT COUNT(*) AS total_students FROM students;
SELECT COUNT(*) AS total_courses FROM courses;
SELECT COUNT(*) AS total_enrollments FROM enrollments;
SELECT COUNT(*) AS total_grades FROM grades;
SELECT COUNT(*) AS total_departments FROM departments;
