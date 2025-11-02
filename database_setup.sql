-- ===============================================
-- STUDENT MANAGEMENT SYSTEM DATABASE SETUP
-- ===============================================
-- This script creates a comprehensive database for managing students,
-- courses, enrollments, and grades. Perfect for demonstrating SQL concepts!

-- Create the database
CREATE DATABASE IF NOT EXISTS student_management_system;
USE student_management_system;

-- ===============================================
-- TABLE CREATION
-- ===============================================

-- 1. STUDENTS TABLE
-- Stores basic student information
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    date_of_birth DATE,
    enrollment_date DATE DEFAULT (CURRENT_DATE),
    gpa DECIMAL(3,2) DEFAULT 0.00,
    status ENUM('Active', 'Inactive', 'Graduated') DEFAULT 'Active'
);

-- 2. DEPARTMENTS TABLE
-- Stores academic departments
CREATE TABLE departments (
    department_id INT PRIMARY KEY AUTO_INCREMENT,
    department_name VARCHAR(100) NOT NULL,
    department_head VARCHAR(100),
    building VARCHAR(50),
    budget DECIMAL(12,2)
);

-- 3. COURSES TABLE
-- Stores course information
CREATE TABLE courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_code VARCHAR(10) UNIQUE NOT NULL,
    course_name VARCHAR(150) NOT NULL,
    credits INT NOT NULL CHECK (credits > 0),
    department_id INT,
    instructor_name VARCHAR(100),
    max_enrollment INT DEFAULT 30,
    semester ENUM('Fall', 'Spring', 'Summer') NOT NULL,
    year YEAR NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

-- 4. ENROLLMENTS TABLE
-- Links students to courses (Many-to-Many relationship)
CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE DEFAULT (CURRENT_DATE),
    status ENUM('Enrolled', 'Dropped', 'Completed') DEFAULT 'Enrolled',
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE,
    UNIQUE KEY unique_enrollment (student_id, course_id)
);

-- 5. GRADES TABLE
-- Stores student grades for assignments and exams
CREATE TABLE grades (
    grade_id INT PRIMARY KEY AUTO_INCREMENT,
    enrollment_id INT NOT NULL,
    assignment_name VARCHAR(100) NOT NULL,
    points_earned DECIMAL(5,2) NOT NULL,
    points_possible DECIMAL(5,2) NOT NULL,
    grade_date DATE DEFAULT (CURRENT_DATE),
    assignment_type ENUM('Homework', 'Quiz', 'Midterm', 'Final', 'Project') NOT NULL,
    FOREIGN KEY (enrollment_id) REFERENCES enrollments(enrollment_id) ON DELETE CASCADE
);

-- 6. ATTENDANCE TABLE
-- Tracks student attendance
CREATE TABLE attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    enrollment_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent', 'Late', 'Excused') NOT NULL,
    notes TEXT,
    FOREIGN KEY (enrollment_id) REFERENCES enrollments(enrollment_id) ON DELETE CASCADE
);

-- ===============================================
-- INDEXES FOR BETTER PERFORMANCE
-- ===============================================

-- Index on frequently searched columns
CREATE INDEX idx_student_email ON students(email);
CREATE INDEX idx_student_name ON students(last_name, first_name);
CREATE INDEX idx_course_code ON courses(course_code);
CREATE INDEX idx_enrollment_student ON enrollments(student_id);
CREATE INDEX idx_enrollment_course ON enrollments(course_id);
CREATE INDEX idx_grades_enrollment ON grades(enrollment_id);

-- ===============================================
-- VIEWS FOR COMMON QUERIES
-- ===============================================

-- View: Student Course Summary
CREATE VIEW student_course_summary AS
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    s.email,
    c.course_code,
    c.course_name,
    c.credits,
    e.status AS enrollment_status,
    d.department_name
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
JOIN departments d ON c.department_id = d.department_id;

-- View: Course Statistics
CREATE VIEW course_statistics AS
SELECT 
    c.course_id,
    c.course_code,
    c.course_name,
    c.max_enrollment,
    COUNT(e.student_id) AS current_enrollment,
    (c.max_enrollment - COUNT(e.student_id)) AS available_spots,
    ROUND(AVG(g.points_earned / g.points_possible * 100), 2) AS average_grade
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id AND e.status = 'Enrolled'
LEFT JOIN grades g ON e.enrollment_id = g.enrollment_id
GROUP BY c.course_id, c.course_code, c.course_name, c.max_enrollment;

-- ===============================================
-- STORED PROCEDURES
-- ===============================================

DELIMITER //

-- Procedure to calculate student GPA
CREATE PROCEDURE CalculateStudentGPA(IN student_id_param INT)
BEGIN
    DECLARE student_gpa DECIMAL(3,2);
    
    SELECT ROUND(
        SUM(g.points_earned / g.points_possible * c.credits) / SUM(c.credits), 2
    ) INTO student_gpa
    FROM grades g
    JOIN enrollments e ON g.enrollment_id = e.enrollment_id
    JOIN courses c ON e.course_id = c.course_id
    WHERE e.student_id = student_id_param
    AND e.status = 'Completed';
    
    UPDATE students 
    SET gpa = COALESCE(student_gpa, 0.00)
    WHERE student_id = student_id_param;
    
    SELECT CONCAT('GPA updated for student ID: ', student_id_param, ' - New GPA: ', COALESCE(student_gpa, 0.00)) AS result;
END //

-- Procedure to enroll student in course
CREATE PROCEDURE EnrollStudent(
    IN student_id_param INT,
    IN course_id_param INT
)
BEGIN
    DECLARE enrollment_count INT;
    DECLARE max_enrollment_count INT;
    
    -- Check if course is full
    SELECT COUNT(*), c.max_enrollment 
    INTO enrollment_count, max_enrollment_count
    FROM enrollments e
    JOIN courses c ON e.course_id = c.course_id
    WHERE e.course_id = course_id_param 
    AND e.status = 'Enrolled'
    AND c.course_id = course_id_param;
    
    IF enrollment_count < max_enrollment_count THEN
        INSERT INTO enrollments (student_id, course_id) 
        VALUES (student_id_param, course_id_param);
        SELECT 'Student successfully enrolled!' AS result;
    ELSE
        SELECT 'Course is full! Cannot enroll student.' AS result;
    END IF;
END //

DELIMITER ;

-- ===============================================
-- TRIGGERS
-- ===============================================

DELIMITER //

-- Trigger to update GPA when grades are inserted/updated
CREATE TRIGGER update_gpa_after_grade
AFTER INSERT ON grades
FOR EACH ROW
BEGIN
    DECLARE student_id_var INT;
    
    SELECT e.student_id INTO student_id_var
    FROM enrollments e
    WHERE e.enrollment_id = NEW.enrollment_id;
    
    CALL CalculateStudentGPA(student_id_var);
END //

DELIMITER ;

-- ===============================================
-- SUCCESS MESSAGE
-- ===============================================

SELECT 'Database setup completed successfully! All tables, views, procedures, and triggers created.' AS status;
