-- College Management System Database Schema
-- Drop existing database to start fresh
DROP DATABASE IF EXISTS college_management;

-- Create Database
CREATE DATABASE college_management;
USE college_management;

-- Temporarily disable foreign key checks during import
SET FOREIGN_KEY_CHECKS=0;

-- Create Students Table
CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL,
    enrollment_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Create Courses Table
CREATE TABLE courses (
    id INT PRIMARY KEY AUTO_INCREMENT,
    course_code VARCHAR(50) UNIQUE NOT NULL,
    course_name VARCHAR(100) NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    credits INT NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Create Grades Table (Student Results)
CREATE TABLE grades (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    marks DECIMAL(5, 2) NOT NULL,
    grade VARCHAR(2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    UNIQUE KEY unique_student_course (student_id, course_id)
);

-- Create Users Table (Authentication)
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash CHAR(64) NOT NULL,
    role ENUM('admin', 'staff', 'student') NOT NULL DEFAULT 'staff',
    is_active TINYINT(1) NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Create Indexes for Better Query Performance
CREATE INDEX idx_student_id ON grades(student_id);
CREATE INDEX idx_course_id ON grades(course_id);
CREATE INDEX idx_student_email ON students(email);

-- Insert 50 Students with Indian Names
INSERT INTO students (name, email, phone, enrollment_date) VALUES
('Aarav Sharma', 'aarav.sharma@college.edu', '9876543210', '2024-01-15'),
('Vivaan Patel', 'vivaan.patel@college.edu', '9876543211', '2024-01-16'),
('Aditya Kumar', 'aditya.kumar@college.edu', '9876543212', '2024-01-17'),
('Arjun Singh', 'arjun.singh@college.edu', '9876543213', '2024-01-18'),
('Rohit Verma', 'rohit.verma@college.edu', '9876543214', '2024-01-19'),
('Sanjay Gupta', 'sanjay.gupta@college.edu', '9876543215', '2024-01-20'),
('Rajesh Nair', 'rajesh.nair@college.edu', '9876543216', '2024-01-21'),
('Nikhil Desai', 'nikhil.desai@college.edu', '9876543217', '2024-01-22'),
('Vikram Rao', 'vikram.rao@college.edu', '9876543218', '2024-01-23'),
('Karthik Menon', 'karthik.menon@college.edu', '9876543219', '2024-01-24'),
('Priya Sharma', 'priya.sharma@college.edu', '9876543220', '2024-01-25'),
('Anjali Singh', 'anjali.singh@college.edu', '9876543221', '2024-01-26'),
('Neha Patel', 'neha.patel@college.edu', '9876543222', '2024-01-27'),
('Pooja Gupta', 'pooja.gupta@college.edu', '9876543223', '2024-01-28'),
('Divya Kumar', 'divya.kumar@college.edu', '9876543224', '2024-01-29'),
('Kavya Nair', 'kavya.nair@college.edu', '9876543225', '2024-01-30'),
('Shreya Verma', 'shreya.verma@college.edu', '9876543226', '2024-02-01'),
('Isha Desai', 'isha.desai@college.edu', '9876543227', '2024-02-02'),
('Riya Rao', 'riya.rao@college.edu', '9876543228', '2024-02-03'),
('Ananya Menon', 'ananya.menon@college.edu', '9876543229', '2024-02-04'),
('Aryan Saxena', 'aryan.saxena@college.edu', '9876543230', '2024-02-05'),
('Harsh Joshi', 'harsh.joshi@college.edu', '9876543231', '2024-02-06'),
('Yash Iyer', 'yash.iyer@college.edu', '9876543232', '2024-02-07'),
('Varun Misra', 'varun.misra@college.edu', '9876543233', '2024-02-08'),
('Manish Pandey', 'manish.pandey@college.edu', '9876543234', '2024-02-09'),
('Suraj Agarwal', 'suraj.agarwal@college.edu', '9876543235', '2024-02-10'),
('Ravi Chopra', 'ravi.chopra@college.edu', '9876543236', '2024-02-11'),
('Naveen Sharma', 'naveen.sharma@college.edu', '9876543237', '2024-02-12'),
('Siddharth Bhat', 'siddharth.bhat@college.edu', '9876543238', '2024-02-13'),
('Mahesh Reddy', 'mahesh.reddy@college.edu', '9876543239', '2024-02-14'),
('Sneha Singh', 'sneha.singh@college.edu', '9876543240', '2024-02-15'),
('Disha Patel', 'disha.patel@college.edu', '9876543241', '2024-02-16'),
('Ishita Gupta', 'ishita.gupta@college.edu', '9876543242', '2024-02-17'),
('Sakshi Kumar', 'sakshi.kumar@college.edu', '9876543243', '2024-02-18'),
('Amrita Nair', 'amrita.nair@college.edu', '9876543244', '2024-02-19'),
('Swati Verma', 'swati.verma@college.edu', '9876543245', '2024-02-20'),
('Kushi Desai', 'kushi.desai@college.edu', '9876543246', '2024-02-21'),
('Tanya Rao', 'tanya.rao@college.edu', '9876543247', '2024-02-22'),
('Meera Menon', 'meera.menon@college.edu', '9876543248', '2024-02-23'),
('Nandini Saxena', 'nandini.saxena@college.edu', '9876543249', '2024-02-24'),
('Riyanka Joshi', 'riyanka.joshi@college.edu', '9876543250', '2024-02-25'),
('Simran Iyer', 'simran.iyer@college.edu', '9876543251', '2024-02-26'),
('Vidya Misra', 'vidya.misra@college.edu', '9876543252', '2024-02-27'),
('Aisha Pandey', 'aisha.pandey@college.edu', '9876543253', '2024-02-28'),
('Bhavna Agarwal', 'bhavna.agarwal@college.edu', '9876543254', '2024-03-01'),
('Chitra Chopra', 'chitra.chopra@college.edu', '9876543255', '2024-03-02'),
('Deepa Sharma', 'deepa.sharma@college.edu', '9876543256', '2024-03-03'),
('Esha Bhat', 'esha.bhat@college.edu', '9876543257', '2024-03-04'),
('Falguni Reddy', 'falguni.reddy@college.edu', '9876543258', '2024-03-05');

-- Insert 5 Courses
INSERT INTO courses (course_code, course_name, instructor, credits, description) VALUES
('CS101', 'Introduction to Programming', 'Dr. Smith', 3, 'Learn the basics of programming with Python'),
('CS102', 'Data Structures', 'Dr. Johnson', 3, 'Advanced data structures and algorithms'),
('CS103', 'Web Development', 'Dr. Williams', 4, 'Full-stack web development with Python and JavaScript'),
('CS104', 'Database Design', 'Dr. Brown', 3, 'Database design and SQL'),
('CS105', 'Machine Learning', 'Dr. Davis', 4, 'Introduction to machine learning techniques');

-- Insert Grades for all 50 students across 5 courses
INSERT INTO grades (student_id, course_id, marks, grade) VALUES
(1, 1, 92, 'A'), (1, 2, 88, 'B'), (1, 3, 95, 'A'), (1, 4, 87, 'B'), (1, 5, 91, 'A'),
(2, 1, 85, 'B'), (2, 2, 78, 'C'), (2, 3, 82, 'B'), (2, 4, 76, 'C'), (2, 5, 80, 'B'),
(3, 1, 88, 'B'), (3, 2, 91, 'A'), (3, 3, 85, 'B'), (3, 4, 89, 'B'), (3, 5, 93, 'A'),
(4, 1, 98, 'A'), (4, 2, 91, 'A'), (4, 3, 96, 'A'), (4, 4, 94, 'A'), (4, 5, 97, 'A'),
(5, 1, 55, 'D'), (5, 2, 62, 'C'), (5, 3, 48, 'F'), (5, 4, 60, 'C'), (5, 5, 58, 'D'),
(6, 1, 75, 'C'), (6, 2, 72, 'C'), (6, 3, 78, 'C'), (6, 4, 80, 'B'), (6, 5, 74, 'C'),
(7, 1, 82, 'B'), (7, 2, 85, 'B'), (7, 3, 87, 'B'), (7, 4, 83, 'B'), (7, 5, 88, 'B'),
(8, 1, 90, 'A'), (8, 2, 88, 'B'), (8, 3, 92, 'A'), (8, 4, 86, 'B'), (8, 5, 89, 'B'),
(9, 1, 76, 'C'), (9, 2, 79, 'C'), (9, 3, 81, 'B'), (9, 4, 77, 'C'), (9, 5, 82, 'B'),
(10, 1, 95, 'A'), (10, 2, 93, 'A'), (10, 3, 97, 'A'), (10, 4, 91, 'A'), (10, 5, 96, 'A'),
(11, 1, 70, 'C'), (11, 2, 65, 'D'), (11, 3, 68, 'C'), (11, 4, 72, 'C'), (11, 5, 66, 'D'),
(12, 1, 84, 'B'), (12, 2, 86, 'B'), (12, 3, 88, 'B'), (12, 4, 85, 'B'), (12, 5, 87, 'B'),
(13, 1, 92, 'A'), (13, 2, 89, 'B'), (13, 3, 94, 'A'), (13, 4, 90, 'A'), (13, 5, 93, 'A'),
(14, 1, 78, 'C'), (14, 2, 75, 'C'), (14, 3, 80, 'B'), (14, 4, 79, 'C'), (14, 5, 81, 'B'),
(15, 1, 87, 'B'), (15, 2, 84, 'B'), (15, 3, 86, 'B'), (15, 4, 88, 'B'), (15, 5, 85, 'B'),
(16, 1, 91, 'A'), (16, 2, 94, 'A'), (16, 3, 96, 'A'), (16, 4, 92, 'A'), (16, 5, 95, 'A'),
(17, 1, 72, 'C'), (17, 2, 68, 'C'), (17, 3, 75, 'C'), (17, 4, 70, 'C'), (17, 5, 73, 'C'),
(18, 1, 85, 'B'), (18, 2, 82, 'B'), (18, 3, 88, 'B'), (18, 4, 84, 'B'), (18, 5, 86, 'B'),
(19, 1, 89, 'B'), (19, 2, 92, 'A'), (19, 3, 91, 'A'), (19, 4, 87, 'B'), (19, 5, 90, 'A'),
(20, 1, 60, 'C'), (20, 2, 55, 'D'), (20, 3, 62, 'C'), (20, 4, 58, 'D'), (20, 5, 61, 'C'),
(21, 1, 86, 'B'), (21, 2, 88, 'B'), (21, 3, 85, 'B'), (21, 4, 89, 'B'), (21, 5, 87, 'B'),
(22, 1, 94, 'A'), (22, 2, 96, 'A'), (22, 3, 98, 'A'), (22, 4, 95, 'A'), (22, 5, 97, 'A'),
(23, 1, 73, 'C'), (23, 2, 71, 'C'), (23, 3, 74, 'C'), (23, 4, 76, 'C'), (23, 5, 75, 'C'),
(24, 1, 83, 'B'), (24, 2, 81, 'B'), (24, 3, 84, 'B'), (24, 4, 82, 'B'), (24, 5, 85, 'B'),
(25, 1, 90, 'A'), (25, 2, 87, 'B'), (25, 3, 93, 'A'), (25, 4, 88, 'B'), (25, 5, 91, 'A'),
(26, 1, 77, 'C'), (26, 2, 80, 'B'), (26, 3, 79, 'C'), (26, 4, 78, 'C'), (26, 5, 81, 'B'),
(27, 1, 88, 'B'), (27, 2, 90, 'A'), (27, 3, 89, 'B'), (27, 4, 91, 'A'), (27, 5, 92, 'A'),
(28, 1, 64, 'D'), (28, 2, 60, 'C'), (28, 3, 65, 'D'), (28, 4, 62, 'C'), (28, 5, 63, 'D'),
(29, 1, 85, 'B'), (29, 2, 83, 'B'), (29, 3, 87, 'B'), (29, 4, 84, 'B'), (29, 5, 86, 'B'),
(30, 1, 93, 'A'), (30, 2, 95, 'A'), (30, 3, 97, 'A'), (30, 4, 94, 'A'), (30, 5, 96, 'A'),
(31, 1, 74, 'C'), (31, 2, 72, 'C'), (31, 3, 76, 'C'), (31, 4, 73, 'C'), (31, 5, 75, 'C'),
(32, 1, 82, 'B'), (32, 2, 84, 'B'), (32, 3, 86, 'B'), (32, 4, 83, 'B'), (32, 5, 85, 'B'),
(33, 1, 91, 'A'), (33, 2, 89, 'B'), (33, 3, 93, 'A'), (33, 4, 90, 'A'), (33, 5, 92, 'A'),
(34, 1, 78, 'C'), (34, 2, 76, 'C'), (34, 3, 80, 'B'), (34, 4, 77, 'C'), (34, 5, 79, 'C'),
(35, 1, 87, 'B'), (35, 2, 85, 'B'), (35, 3, 88, 'B'), (35, 4, 86, 'B'), (35, 5, 89, 'B'),
(36, 1, 96, 'A'), (36, 2, 94, 'A'), (36, 3, 98, 'A'), (36, 4, 97, 'A'), (36, 5, 95, 'A'),
(37, 1, 69, 'D'), (37, 2, 71, 'C'), (37, 3, 67, 'D'), (37, 4, 70, 'C'), (37, 5, 68, 'C'),
(38, 1, 84, 'B'), (38, 2, 86, 'B'), (38, 3, 88, 'B'), (38, 4, 85, 'B'), (38, 5, 87, 'B'),
(39, 1, 92, 'A'), (39, 2, 90, 'A'), (39, 3, 94, 'A'), (39, 4, 91, 'A'), (39, 5, 93, 'A'),
(40, 1, 76, 'C'), (40, 2, 74, 'C'), (40, 3, 78, 'C'), (40, 4, 75, 'C'), (40, 5, 77, 'C'),
(41, 1, 89, 'B'), (41, 2, 87, 'B'), (41, 3, 91, 'A'), (41, 4, 88, 'B'), (41, 5, 90, 'A'),
(42, 1, 95, 'A'), (42, 2, 93, 'A'), (42, 3, 97, 'A'), (42, 4, 96, 'A'), (42, 5, 94, 'A'),
(43, 1, 70, 'C'), (43, 2, 68, 'C'), (43, 3, 72, 'C'), (43, 4, 69, 'D'), (43, 5, 71, 'C'),
(44, 1, 83, 'B'), (44, 2, 81, 'B'), (44, 3, 85, 'B'), (44, 4, 82, 'B'), (44, 5, 84, 'B'),
(45, 1, 90, 'A'), (45, 2, 88, 'B'), (45, 3, 92, 'A'), (45, 4, 89, 'B'), (45, 5, 91, 'A'),
(46, 1, 77, 'C'), (46, 2, 79, 'C'), (46, 3, 81, 'B'), (46, 4, 78, 'C'), (46, 5, 80, 'B'),
(47, 1, 86, 'B'), (47, 2, 84, 'B'), (47, 3, 87, 'B'), (47, 4, 85, 'B'), (47, 5, 88, 'B'),
(48, 1, 93, 'A'), (48, 2, 91, 'A'), (48, 3, 95, 'A'), (48, 4, 92, 'A'), (48, 5, 94, 'A'),
(49, 1, 65, 'D'), (49, 2, 63, 'D'), (49, 3, 67, 'D'), (49, 4, 64, 'D'), (49, 5, 66, 'D'),
(50, 1, 88, 'B'), (50, 2, 86, 'B'), (50, 3, 90, 'A'), (50, 4, 87, 'B'), (50, 5, 89, 'B');

-- Insert Default Users
INSERT INTO users (username, password_hash, role, is_active) VALUES
('admin', SHA2('password123', 256), 'admin', 1),
('staff1', SHA2('password123', 256), 'staff', 1),
('student1', SHA2('password123', 256), 'student', 1);

-- Re-enable foreign key checks
SET FOREIGN_KEY_CHECKS=1;
