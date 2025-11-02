-- ===============================================
-- SQL DEMONSTRATIONS - STUDENT MANAGEMENT SYSTEM
-- ===============================================
-- This file contains comprehensive SQL examples demonstrating
-- all major SQL operations and concepts for educational purposes

USE student_management_system;

-- ===============================================
-- 1. BASIC SELECT OPERATIONS
-- ===============================================

-- Simple SELECT - View all students
SELECT * FROM students;

-- SELECT with specific columns
SELECT first_name, last_name, email, gpa FROM students;

-- SELECT with WHERE clause
SELECT first_name, last_name, gpa 
FROM students 
WHERE gpa > 3.0;

-- SELECT with ORDER BY
SELECT first_name, last_name, gpa 
FROM students 
ORDER BY gpa DESC;

-- SELECT with LIMIT
SELECT first_name, last_name, gpa 
FROM students 
ORDER BY gpa DESC 
LIMIT 5;

-- ===============================================
-- 2. FILTERING AND CONDITIONAL OPERATIONS
-- ===============================================

-- WHERE with multiple conditions (AND)
SELECT first_name, last_name, enrollment_date 
FROM students 
WHERE status = 'Active' AND gpa > 2.5;

-- WHERE with OR condition
SELECT first_name, last_name, status 
FROM students 
WHERE status = 'Active' OR status = 'Graduated';

-- WHERE with IN operator
SELECT course_code, course_name, credits 
FROM courses 
WHERE department_id IN (1, 2, 3);

-- WHERE with BETWEEN
SELECT first_name, last_name, date_of_birth 
FROM students 
WHERE date_of_birth BETWEEN '2001-01-01' AND '2002-12-31';

-- WHERE with LIKE (pattern matching)
SELECT first_name, last_name, email 
FROM students 
WHERE email LIKE '%@email.com';

-- WHERE with IS NULL / IS NOT NULL
SELECT first_name, last_name, phone 
FROM students 
WHERE phone IS NOT NULL;

-- ===============================================
-- 3. AGGREGATE FUNCTIONS
-- ===============================================

-- COUNT - Total number of students
SELECT COUNT(*) AS total_students FROM students;

-- COUNT with condition
SELECT COUNT(*) AS active_students 
FROM students 
WHERE status = 'Active';

-- AVG - Average GPA
SELECT AVG(gpa) AS average_gpa FROM students;

-- MAX and MIN
SELECT MAX(gpa) AS highest_gpa, MIN(gpa) AS lowest_gpa FROM students;

-- SUM - Total credits offered
SELECT SUM(credits) AS total_credits FROM courses;

-- ===============================================
-- 4. GROUP BY and HAVING
-- ===============================================

-- GROUP BY - Count students by status
SELECT status, COUNT(*) AS student_count 
FROM students 
GROUP BY status;

-- GROUP BY with multiple columns
SELECT department_id, semester, COUNT(*) AS course_count 
FROM courses 
GROUP BY department_id, semester;

-- GROUP BY with HAVING
SELECT department_id, COUNT(*) AS course_count 
FROM courses 
GROUP BY department_id 
HAVING COUNT(*) > 2;

-- GROUP BY with aggregate functions
SELECT 
    c.department_id,
    d.department_name,
    COUNT(*) AS course_count,
    AVG(c.credits) AS avg_credits
FROM courses c
JOIN departments d ON c.department_id = d.department_id
GROUP BY c.department_id, d.department_name;

-- ===============================================
-- 5. JOINS - INNER, LEFT, RIGHT, FULL OUTER
-- ===============================================

-- INNER JOIN - Students with their enrollments
SELECT 
    s.first_name,
    s.last_name,
    c.course_code,
    c.course_name
FROM students s
INNER JOIN enrollments e ON s.student_id = e.student_id
INNER JOIN courses c ON e.course_id = c.course_id;

-- LEFT JOIN - All students and their enrollments (including students with no enrollments)
SELECT 
    s.first_name,
    s.last_name,
    c.course_code,
    c.course_name
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
LEFT JOIN courses c ON e.course_id = c.course_id;

-- RIGHT JOIN - All courses and enrolled students
SELECT 
    c.course_code,
    c.course_name,
    s.first_name,
    s.last_name
FROM students s
RIGHT JOIN enrollments e ON s.student_id = e.student_id
RIGHT JOIN courses c ON e.course_id = c.course_id;

-- Multiple JOINs - Complete student course information
SELECT 
    s.first_name,
    s.last_name,
    c.course_code,
    c.course_name,
    d.department_name,
    e.status AS enrollment_status
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
JOIN courses c ON e.course_id = c.course_id
JOIN departments d ON c.department_id = d.department_id
ORDER BY s.last_name, s.first_name;

-- ===============================================
-- 6. SUBQUERIES
-- ===============================================

-- Subquery in WHERE clause - Students with above average GPA
SELECT first_name, last_name, gpa
FROM students
WHERE gpa > (SELECT AVG(gpa) FROM students WHERE gpa > 0);

-- Subquery with IN - Students enrolled in Computer Science courses
SELECT first_name, last_name
FROM students
WHERE student_id IN (
    SELECT DISTINCT e.student_id
    FROM enrollments e
    JOIN courses c ON e.course_id = c.course_id
    WHERE c.department_id = 1
);

-- Correlated subquery - Students with grades above course average
SELECT DISTINCT s.first_name, s.last_name
FROM students s
WHERE EXISTS (
    SELECT 1
    FROM enrollments e
    JOIN grades g ON e.enrollment_id = g.enrollment_id
    WHERE e.student_id = s.student_id
    AND g.points_earned/g.points_possible > (
        SELECT AVG(g2.points_earned/g2.points_possible)
        FROM grades g2
        JOIN enrollments e2 ON g2.enrollment_id = e2.enrollment_id
        WHERE e2.course_id = e.course_id
    )
);

-- ===============================================
-- 7. WINDOW FUNCTIONS (Advanced)
-- ===============================================

-- ROW_NUMBER - Rank students by GPA
SELECT 
    first_name,
    last_name,
    gpa,
    ROW_NUMBER() OVER (ORDER BY gpa DESC) AS gpa_rank
FROM students
WHERE gpa > 0;

-- RANK and DENSE_RANK
SELECT 
    first_name,
    last_name,
    gpa,
    RANK() OVER (ORDER BY gpa DESC) AS rank_with_gaps,
    DENSE_RANK() OVER (ORDER BY gpa DESC) AS dense_rank
FROM students
WHERE gpa > 0;

-- Partition by department
SELECT 
    c.course_code,
    c.course_name,
    d.department_name,
    c.credits,
    AVG(c.credits) OVER (PARTITION BY c.department_id) AS dept_avg_credits
FROM courses c
JOIN departments d ON c.department_id = d.department_id;

-- ===============================================
-- 8. CASE STATEMENTS
-- ===============================================

-- Simple CASE - Categorize GPA
SELECT 
    first_name,
    last_name,
    gpa,
    CASE 
        WHEN gpa >= 3.7 THEN 'Excellent'
        WHEN gpa >= 3.0 THEN 'Good'
        WHEN gpa >= 2.0 THEN 'Satisfactory'
        WHEN gpa > 0 THEN 'Needs Improvement'
        ELSE 'No GPA'
    END AS performance_category
FROM students;

-- CASE in aggregate
SELECT 
    status,
    COUNT(*) AS total_students,
    COUNT(CASE WHEN gpa >= 3.0 THEN 1 END) AS high_gpa_students,
    COUNT(CASE WHEN gpa < 3.0 AND gpa > 0 THEN 1 END) AS low_gpa_students
FROM students
GROUP BY status;

-- ===============================================
-- 9. STRING FUNCTIONS
-- ===============================================

-- CONCAT - Full names
SELECT 
    CONCAT(first_name, ' ', last_name) AS full_name,
    email
FROM students;

-- UPPER, LOWER, LENGTH
SELECT 
    UPPER(first_name) AS first_name_upper,
    LOWER(last_name) AS last_name_lower,
    LENGTH(email) AS email_length
FROM students;

-- SUBSTRING and REPLACE
SELECT 
    email,
    SUBSTRING(email, 1, LOCATE('@', email) - 1) AS username,
    REPLACE(email, '@email.com', '@university.edu') AS university_email
FROM students;

-- ===============================================
-- 10. DATE FUNCTIONS
-- ===============================================

-- Date calculations
SELECT 
    first_name,
    last_name,
    date_of_birth,
    TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE()) AS age,
    DATEDIFF(CURDATE(), enrollment_date) AS days_enrolled
FROM students;

-- Date formatting
SELECT 
    first_name,
    last_name,
    DATE_FORMAT(date_of_birth, '%M %d, %Y') AS formatted_birth_date,
    DATE_FORMAT(enrollment_date, '%W, %M %d, %Y') AS formatted_enrollment_date
FROM students;

-- ===============================================
-- 11. INSERT OPERATIONS
-- ===============================================

-- Basic INSERT
INSERT INTO students (first_name, last_name, email, phone, date_of_birth, status)
VALUES ('New', 'Student', 'new.student@email.com', '555-9999', '2002-06-15', 'Active');

-- INSERT with SELECT (copying data)
INSERT INTO students (first_name, last_name, email, phone, date_of_birth, status)
SELECT 
    CONCAT('Copy_', first_name),
    last_name,
    REPLACE(email, '@email.com', '@copy.com'),
    phone,
    date_of_birth,
    'Inactive'
FROM students 
WHERE student_id = 1;

-- ===============================================
-- 12. UPDATE OPERATIONS
-- ===============================================

-- Basic UPDATE
UPDATE students 
SET phone = '555-1234' 
WHERE email = 'new.student@email.com';

-- UPDATE with JOIN
UPDATE students s
JOIN (
    SELECT 
        e.student_id,
        AVG(g.points_earned / g.points_possible * 4.0) AS calculated_gpa
    FROM enrollments e
    JOIN grades g ON e.enrollment_id = g.enrollment_id
    WHERE e.status = 'Completed'
    GROUP BY e.student_id
) calc ON s.student_id = calc.student_id
SET s.gpa = calc.calculated_gpa;

-- Conditional UPDATE
UPDATE courses 
SET max_enrollment = max_enrollment + 5 
WHERE department_id = 1 AND max_enrollment < 25;

-- ===============================================
-- 13. DELETE OPERATIONS
-- ===============================================

-- Basic DELETE
DELETE FROM students 
WHERE email LIKE '%@copy.com';

-- DELETE with JOIN (remove enrollments for inactive students)
DELETE e FROM enrollments e
JOIN students s ON e.student_id = s.student_id
WHERE s.status = 'Inactive';

-- ===============================================
-- 14. COMPLEX QUERIES FOR ANALYSIS
-- ===============================================

-- Student Performance Report
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    s.gpa,
    COUNT(DISTINCT e.course_id) AS courses_enrolled,
    COUNT(DISTINCT CASE WHEN e.status = 'Completed' THEN e.course_id END) AS courses_completed,
    AVG(g.points_earned / g.points_possible * 100) AS average_grade_percentage
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
LEFT JOIN grades g ON e.enrollment_id = g.enrollment_id
WHERE s.status = 'Active'
GROUP BY s.student_id, s.first_name, s.last_name, s.gpa
ORDER BY s.gpa DESC;

-- Course Popularity and Performance
SELECT 
    c.course_code,
    c.course_name,
    d.department_name,
    COUNT(DISTINCT e.student_id) AS enrolled_students,
    c.max_enrollment,
    ROUND(COUNT(DISTINCT e.student_id) / c.max_enrollment * 100, 2) AS enrollment_percentage,
    AVG(g.points_earned / g.points_possible * 100) AS average_grade,
    COUNT(g.grade_id) AS total_assignments
FROM courses c
JOIN departments d ON c.department_id = d.department_id
LEFT JOIN enrollments e ON c.course_id = e.course_id
LEFT JOIN grades g ON e.enrollment_id = g.enrollment_id
GROUP BY c.course_id, c.course_code, c.course_name, d.department_name, c.max_enrollment
ORDER BY enrollment_percentage DESC;

-- Department Statistics
SELECT 
    d.department_name,
    d.budget,
    COUNT(DISTINCT c.course_id) AS total_courses,
    COUNT(DISTINCT e.student_id) AS total_students,
    AVG(c.credits) AS avg_course_credits,
    SUM(c.credits) AS total_credits_offered
FROM departments d
LEFT JOIN courses c ON d.department_id = c.department_id
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY d.department_id, d.department_name, d.budget
ORDER BY total_students DESC;

-- ===============================================
-- 15. VIEWS USAGE
-- ===============================================

-- Using the pre-created views
SELECT * FROM student_course_summary 
WHERE department_name = 'Computer Science';

SELECT * FROM course_statistics 
ORDER BY average_grade DESC;

-- ===============================================
-- SUCCESS MESSAGE
-- ===============================================

SELECT 'SQL demonstrations completed! All major SQL concepts covered.' AS status;
