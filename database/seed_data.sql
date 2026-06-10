-- ============================================================
-- AI-Enhanced Online Examination System
-- Seed Data — Sample Records for Testing
-- ============================================================

USE ai_exam_system;

-- ── Users ──────────────────────────────────────────────────────────────────
-- Passwords are all: Test@1234 (bcrypt hashed)
-- Hash generated with bcrypt rounds=12

INSERT INTO users (full_name, email, hashed_password, role, is_active, is_verified) VALUES
-- Admin (Password: Admin@123)
('System Administrator', 'admin@examportal.com',
 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY4cDJCbVrNuoHm', 'admin', 1, 1),

-- Teachers (Password: Teacher@123)
('Dr. Rajesh Kumar', 'rajesh.kumar@examportal.com',
 '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'teacher', 1, 1),

('Prof. Meena Sharma', 'meena.sharma@examportal.com',
 '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'teacher', 1, 1),

-- Students (Password: Student@123)
('Arjun Patel', 'arjun.patel@student.com',
 '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'student', 1, 1),

('Priya Singh', 'priya.singh@student.com',
 '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'student', 1, 1),

('Rohit Verma', 'rohit.verma@student.com',
 '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'student', 1, 1);

-- ── Courses ───────────────────────────────────────────────────────────────
INSERT INTO courses (name, code, description, duration_years, is_active, created_by) VALUES
('Master of Computer Applications', 'MCA', 'Two-year postgraduate program in Computer Applications', 2, 1, 1),
('Bachelor of Computer Applications', 'BCA', 'Three-year undergraduate program in Computer Applications', 3, 1, 1),
('Master of Science in Computer Science', 'MSC-CS', 'Two-year postgraduate program in Computer Science', 2, 1, 1);

-- ── Subjects ─────────────────────────────────────────────────────────────
INSERT INTO subjects (name, code, description, course_id, semester, credits, is_active, created_by) VALUES
('Data Structures and Algorithms', 'MCA-DSA', 'Fundamental data structures and algorithm design', 1, 1, 4, 1, 1),
('Database Management Systems', 'MCA-DBMS', 'Relational databases, SQL, normalization', 1, 1, 4, 1, 1),
('Python Programming', 'MCA-PY', 'Advanced Python programming and frameworks', 1, 2, 4, 1, 1),
('Web Technologies', 'MCA-WT', 'HTML, CSS, JavaScript, and web frameworks', 1, 2, 4, 1, 1),
('Artificial Intelligence', 'MCA-AI', 'Fundamentals of AI, ML, and deep learning', 1, 3, 4, 1, 1),
('Software Engineering', 'MCA-SE', 'SDLC, design patterns, and project management', 1, 3, 4, 1, 1);

-- ── Teacher Profiles ─────────────────────────────────────────────────────
INSERT INTO teacher_profiles (user_id, employee_id, department, qualification, specialization, joining_date) VALUES
(2, 'EMP001', 'Computer Science', 'Ph.D. Computer Science', 'Algorithms and Data Structures', '2020-07-15'),
(3, 'EMP002', 'Computer Science', 'M.Tech. Computer Science', 'Database Systems and Web Technologies', '2021-01-10');

-- ── Student Profiles ──────────────────────────────────────────────────────
INSERT INTO student_profiles (user_id, roll_number, course_id, semester, batch_year) VALUES
(4, 'MCA2024001', 1, 3, 2024),
(5, 'MCA2024002', 1, 3, 2024),
(6, 'MCA2024003', 1, 3, 2024);

-- ── Teacher-Subject Assignments ────────────────────────────────────────────
INSERT INTO teacher_subjects (teacher_id, subject_id) VALUES
(2, 1), (2, 2), (2, 5),  -- Dr. Rajesh teaches DSA, DBMS, AI
(3, 3), (3, 4), (3, 6);  -- Prof. Meena teaches Python, Web Tech, SE

-- ── Sample Questions ──────────────────────────────────────────────────────
INSERT INTO question_bank (subject_id, created_by, question_text, question_type, difficulty, marks,
    option_a, option_b, option_c, option_d, correct_option, topic, is_ai_generated) VALUES

-- DSA MCQs
(1, 2, 'What is the time complexity of Binary Search?', 'mcq', 'easy', 1,
    'O(n)', 'O(log n)', 'O(n log n)', 'O(n²)', 'B', 'Searching', 0),

(1, 2, 'Which data structure uses LIFO principle?', 'mcq', 'easy', 1,
    'Queue', 'Stack', 'Linked List', 'Tree', 'B', 'Stack', 0),

(1, 2, 'What is the height of a balanced binary tree with n nodes?', 'mcq', 'medium', 2,
    'O(n)', 'O(log n)', 'O(n log n)', 'O(1)', 'B', 'Binary Trees', 0),

(1, 2, 'Which sorting algorithm has the best average case time complexity?', 'mcq', 'medium', 2,
    'Bubble Sort', 'Selection Sort', 'Merge Sort', 'Insertion Sort', 'C', 'Sorting', 0),

(1, 2, 'In Dijkstra''s algorithm, what data structure is used for efficient implementation?', 'mcq', 'hard', 3,
    'Stack', 'Queue', 'Priority Queue (Min-Heap)', 'Hash Table', 'C', 'Graph Algorithms', 0),

-- DSA Subjective
(1, 2, 'Explain the concept of dynamic programming and how it differs from recursion. Give an example.',
    'subjective', 'medium', 10,
    NULL, NULL, NULL, NULL, NULL, 'Dynamic Programming', 0),

-- DBMS MCQs
(2, 2, 'Which SQL command is used to remove all records from a table without deleting the table?', 'mcq', 'easy', 1,
    'DELETE', 'DROP', 'TRUNCATE', 'REMOVE', 'C', 'SQL Commands', 0),

(2, 2, 'What does ACID stand for in database transactions?', 'mcq', 'medium', 2,
    'Accuracy, Consistency, Isolation, Durability',
    'Atomicity, Consistency, Isolation, Durability',
    'Atomicity, Completeness, Integrity, Durability',
    'Accuracy, Completeness, Isolation, Durability', 'B', 'Transactions', 0),

(2, 2, 'Which normal form eliminates transitive dependencies?', 'mcq', 'medium', 2,
    '1NF', '2NF', '3NF', 'BCNF', 'C', 'Normalization', 0);

