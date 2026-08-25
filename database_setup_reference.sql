-- =========================================================
-- STUDENT PLACEMENT MANAGEMENT SYSTEM
-- DATABASE UPDATE FOR CURRENT CLASSROOM ASSIGNMENT
-- Run these commands manually in XAMPP MySQL/MariaDB
-- =========================================================

USE py89;


-- ---------------------------------------------------------
-- 1. Make sure admin exists
-- ---------------------------------------------------------
SELECT * FROM login;


-- ---------------------------------------------------------
-- 2. Add HOD login if it does not already exist
-- ---------------------------------------------------------
INSERT INTO login
(name, password, address, city, phone)
VALUES
('hod', 'hod', 'Ambala', 'Ambala', '7777777777');


-- ---------------------------------------------------------
-- 3. STUDENT TABLE
--
-- If your student table ALREADY EXISTS from the previous
-- assignment, do NOT recreate it.
--
-- Add only the new password column:
-- ---------------------------------------------------------
ALTER TABLE student
ADD password VARCHAR(50) AFTER rollno;


-- If you have NOT created student table at all, use this
-- instead of ALTER TABLE:
/*
CREATE TABLE student
(
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50),
    rollno VARCHAR(30),
    password VARCHAR(50),
    father VARCHAR(50),
    phone VARCHAR(15),
    email VARCHAR(100),
    year_pass VARCHAR(10),
    college VARCHAR(100),
    university VARCHAR(100),
    marks VARCHAR(20),
    percentage VARCHAR(20)
);
*/


-- ---------------------------------------------------------
-- 4. COMPANY TABLE
--
-- You said company table is already created.
-- Check it:
-- ---------------------------------------------------------
DESCRIBE company;
SELECT * FROM company;


-- ---------------------------------------------------------
-- 5. REASONING QUESTION TABLE
-- ---------------------------------------------------------
CREATE TABLE reasoning
(
    qno INT PRIMARY KEY AUTO_INCREMENT,
    question VARCHAR(500),
    option1 VARCHAR(200),
    option2 VARCHAR(200),
    option3 VARCHAR(200),
    option4 VARCHAR(200),
    answer VARCHAR(200)
);


-- ---------------------------------------------------------
-- 6. APTITUDE QUESTION TABLE
-- ---------------------------------------------------------
CREATE TABLE aptitude
(
    qno INT PRIMARY KEY AUTO_INCREMENT,
    question VARCHAR(500),
    option1 VARCHAR(200),
    option2 VARCHAR(200),
    option3 VARCHAR(200),
    option4 VARCHAR(200),
    answer VARCHAR(200)
);


-- ---------------------------------------------------------
-- 7. ENGLISH QUESTION TABLE
-- ---------------------------------------------------------
CREATE TABLE english
(
    qno INT PRIMARY KEY AUTO_INCREMENT,
    question VARCHAR(500),
    option1 VARCHAR(200),
    option2 VARCHAR(200),
    option3 VARCHAR(200),
    option4 VARCHAR(200),
    answer VARCHAR(200)
);


-- ---------------------------------------------------------
-- 8. GK QUESTION TABLE
-- ---------------------------------------------------------
CREATE TABLE gk
(
    qno INT PRIMARY KEY AUTO_INCREMENT,
    question VARCHAR(500),
    option1 VARCHAR(200),
    option2 VARCHAR(200),
    option3 VARCHAR(200),
    option4 VARCHAR(200),
    answer VARCHAR(200)
);


-- ---------------------------------------------------------
-- 9. SAMPLE QUESTIONS
--
-- Sir's note says 10 questions.
-- The exact question set was not supplied.
-- Below are ONLY sample rows to prove the flow.
-- You can manually insert Sir's real 10 questions later.
-- ---------------------------------------------------------

INSERT INTO reasoning
(question, option1, option2, option3, option4, answer)
VALUES
(
    'What comes next: 2, 4, 6, 8, ?',
    '9',
    '10',
    '11',
    '12',
    '10'
);


INSERT INTO aptitude
(question, option1, option2, option3, option4, answer)
VALUES
(
    'What is 20 percent of 100?',
    '10',
    '20',
    '30',
    '40',
    '20'
);


INSERT INTO english
(question, option1, option2, option3, option4, answer)
VALUES
(
    'Choose the correct plural of child.',
    'childs',
    'children',
    'childes',
    'childrens',
    'children'
);


INSERT INTO gk
(question, option1, option2, option3, option4, answer)
VALUES
(
    'What is the capital of India?',
    'Mumbai',
    'New Delhi',
    'Kolkata',
    'Chennai',
    'New Delhi'
);


-- ---------------------------------------------------------
-- 10. CHECK EVERYTHING
-- ---------------------------------------------------------
SHOW TABLES;

SELECT * FROM student;
SELECT * FROM company;
SELECT * FROM reasoning;
SELECT * FROM aptitude;
SELECT * FROM english;
SELECT * FROM gk;
