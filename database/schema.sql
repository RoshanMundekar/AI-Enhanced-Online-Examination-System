-- ============================================================
-- AI-Enhanced Online Examination System
-- Complete MySQL 8 Database Schema
-- Author: MCA Final Year Project
-- ============================================================

CREATE DATABASE IF NOT EXISTS ai_exam_system
    CHARACTER SET utf8
    COLLATE utf8_unicode_ci;

USE ai_exam_system;

-- ============================================================
-- TABLE 1: users
-- Central authentication table for all user types
-- ============================================================
CREATE TABLE IF NOT EXISTS users (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    full_name       VARCHAR(150)        NOT NULL,
    email           VARCHAR(255)        NOT NULL UNIQUE,
    hashed_password VARCHAR(255)        NOT NULL,
    role            ENUM('admin','teacher','student') NOT NULL DEFAULT 'student',
    is_active       BOOLEAN             NOT NULL DEFAULT TRUE,
    is_verified     BOOLEAN             NOT NULL DEFAULT FALSE,
    profile_image   VARCHAR(500)        DEFAULT NULL,
    phone           VARCHAR(20)         DEFAULT NULL,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    last_login      DATETIME            DEFAULT NULL,
    INDEX idx_users_email (email),
    INDEX idx_users_role (role),
    INDEX idx_users_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 2: courses
-- Academic courses offered in the institution
-- ============================================================
CREATE TABLE IF NOT EXISTS courses (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(200)        NOT NULL,
    code            VARCHAR(20)         NOT NULL UNIQUE,
    description     TEXT                DEFAULT NULL,
    duration_years  INT                 NOT NULL DEFAULT 2,
    is_active       BOOLEAN             NOT NULL DEFAULT TRUE,
    created_by      INT                 NOT NULL,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_courses_code (code),
    INDEX idx_courses_active (is_active),
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 3: subjects
-- Subjects belonging to courses
-- ============================================================
CREATE TABLE IF NOT EXISTS subjects (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(200)        NOT NULL,
    code            VARCHAR(20)         NOT NULL UNIQUE,
    description     TEXT                DEFAULT NULL,
    course_id       INT                 NOT NULL,
    semester        INT                 NOT NULL DEFAULT 1,
    credits         INT                 NOT NULL DEFAULT 4,
    is_active       BOOLEAN             NOT NULL DEFAULT TRUE,
    created_by      INT                 NOT NULL,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_subjects_course (course_id),
    INDEX idx_subjects_code (code),
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 4: teacher_profiles
-- Extended profile data for teachers
-- ============================================================
CREATE TABLE IF NOT EXISTS teacher_profiles (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT                 NOT NULL UNIQUE,
    employee_id     VARCHAR(50)         NOT NULL UNIQUE,
    department      VARCHAR(150)        DEFAULT NULL,
    qualification   VARCHAR(200)        DEFAULT NULL,
    specialization  VARCHAR(200)        DEFAULT NULL,
    joining_date    DATE                DEFAULT NULL,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 5: student_profiles
-- Extended profile data for students
-- ============================================================
CREATE TABLE IF NOT EXISTS student_profiles (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT                 NOT NULL UNIQUE,
    roll_number     VARCHAR(50)         NOT NULL UNIQUE,
    course_id       INT                 NOT NULL,
    semester        INT                 NOT NULL DEFAULT 1,
    batch_year      INT                 NOT NULL,
    date_of_birth   DATE                DEFAULT NULL,
    address         TEXT                DEFAULT NULL,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_student_roll (roll_number),
    INDEX idx_student_course (course_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 6: teacher_subjects
-- Many-to-many: teachers assigned to subjects
-- ============================================================
CREATE TABLE IF NOT EXISTS teacher_subjects (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    teacher_id      INT                 NOT NULL,
    subject_id      INT                 NOT NULL,
    assigned_at     DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_teacher_subject (teacher_id, subject_id),
    FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 7: question_bank
-- Master question repository
-- ============================================================
CREATE TABLE IF NOT EXISTS question_bank (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    subject_id      INT                 NOT NULL,
    created_by      INT                 NOT NULL,
    question_text   TEXT                NOT NULL,
    question_type   ENUM('mcq','subjective','true_false') NOT NULL DEFAULT 'mcq',
    difficulty      ENUM('easy','medium','hard') NOT NULL DEFAULT 'medium',
    marks           DECIMAL(5,2)        NOT NULL DEFAULT 1.00,
    -- MCQ specific
    option_a        TEXT                DEFAULT NULL,
    option_b        TEXT                DEFAULT NULL,
    option_c        TEXT                DEFAULT NULL,
    option_d        TEXT                DEFAULT NULL,
    correct_option  ENUM('A','B','C','D') DEFAULT NULL,
    -- Subjective specific
    model_answer    TEXT                DEFAULT NULL,
    keywords        TEXT                DEFAULT NULL,
    -- Metadata
    topic           VARCHAR(200)        DEFAULT NULL,
    is_ai_generated BOOLEAN             NOT NULL DEFAULT FALSE,
    is_active       BOOLEAN             NOT NULL DEFAULT TRUE,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_qb_subject (subject_id),
    INDEX idx_qb_type (question_type),
    INDEX idx_qb_difficulty (difficulty),
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 8: exams
-- Exam scheduling and configuration
-- ============================================================
CREATE TABLE IF NOT EXISTS exams (
    id                      INT AUTO_INCREMENT PRIMARY KEY,
    title                   VARCHAR(300)        NOT NULL,
    description             TEXT                DEFAULT NULL,
    subject_id              INT                 NOT NULL,
    created_by              INT                 NOT NULL,
    -- Timing
    start_datetime          DATETIME            NOT NULL,
    end_datetime            DATETIME            NOT NULL,
    duration_minutes        INT                 NOT NULL DEFAULT 60,
    -- Configuration
    total_marks             DECIMAL(7,2)        NOT NULL DEFAULT 100.00,
    passing_marks           DECIMAL(7,2)        NOT NULL DEFAULT 40.00,
    total_questions         INT                 NOT NULL DEFAULT 0,
    mcq_count               INT                 NOT NULL DEFAULT 0,
    subjective_count        INT                 NOT NULL DEFAULT 0,
    -- Rules
    negative_marking        BOOLEAN             NOT NULL DEFAULT FALSE,
    negative_marks_per_q    DECIMAL(4,2)        NOT NULL DEFAULT 0.25,
    shuffle_questions       BOOLEAN             NOT NULL DEFAULT TRUE,
    shuffle_options         BOOLEAN             NOT NULL DEFAULT TRUE,
    allow_review            BOOLEAN             NOT NULL DEFAULT TRUE,
    -- Proctoring
    tab_switch_limit        INT                 NOT NULL DEFAULT 3,
    fullscreen_required     BOOLEAN             NOT NULL DEFAULT TRUE,
    webcam_required         BOOLEAN             NOT NULL DEFAULT FALSE,
    -- Status
    status                  ENUM('draft','published','active','completed','cancelled') NOT NULL DEFAULT 'draft',
    instructions            TEXT                DEFAULT NULL,
    created_at              DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at              DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_exams_subject (subject_id),
    INDEX idx_exams_status (status),
    INDEX idx_exams_dates (start_datetime, end_datetime),
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE RESTRICT,
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 9: exam_questions
-- Questions assigned to a specific exam
-- ============================================================
CREATE TABLE IF NOT EXISTS exam_questions (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    exam_id         INT                 NOT NULL,
    question_id     INT                 NOT NULL,
    order_number    INT                 NOT NULL DEFAULT 1,
    marks           DECIMAL(5,2)        NOT NULL DEFAULT 1.00,
    UNIQUE KEY uq_exam_question (exam_id, question_id),
    INDEX idx_eq_exam (exam_id),
    FOREIGN KEY (exam_id) REFERENCES exams(id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES question_bank(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 10: exam_enrollments
-- Students enrolled/eligible for exams
-- ============================================================
CREATE TABLE IF NOT EXISTS exam_enrollments (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    exam_id         INT                 NOT NULL,
    student_id      INT                 NOT NULL,
    enrolled_at     DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_enrollment (exam_id, student_id),
    FOREIGN KEY (exam_id) REFERENCES exams(id) ON DELETE CASCADE,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 11: attempts
-- Each student's exam attempt session
-- ============================================================
CREATE TABLE IF NOT EXISTS attempts (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    exam_id             INT                 NOT NULL,
    student_id          INT                 NOT NULL,
    -- Timing
    started_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    submitted_at        DATETIME            DEFAULT NULL,
    time_taken_seconds  INT                 DEFAULT NULL,
    -- Status
    status              ENUM('in_progress','submitted','auto_submitted','terminated') NOT NULL DEFAULT 'in_progress',
    -- Proctoring
    tab_switch_count    INT                 NOT NULL DEFAULT 0,
    fullscreen_exits    INT                 NOT NULL DEFAULT 0,
    suspicious_activity BOOLEAN             NOT NULL DEFAULT FALSE,
    -- Scoring (populated after evaluation)
    total_marks         DECIMAL(7,2)        DEFAULT NULL,
    obtained_marks      DECIMAL(7,2)        DEFAULT NULL,
    percentage          DECIMAL(5,2)        DEFAULT NULL,
    is_passed           BOOLEAN             DEFAULT NULL,
    -- AI Evaluation
    ai_evaluated        BOOLEAN             NOT NULL DEFAULT FALSE,
    evaluation_completed_at DATETIME        DEFAULT NULL,
    created_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_attempts_exam (exam_id),
    INDEX idx_attempts_student (student_id),
    INDEX idx_attempts_status (status),
    UNIQUE KEY uq_attempt (exam_id, student_id),
    FOREIGN KEY (exam_id) REFERENCES exams(id) ON DELETE RESTRICT,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 12: answers
-- Student answers for each question in an attempt
-- ============================================================
CREATE TABLE IF NOT EXISTS answers (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    attempt_id          INT                 NOT NULL,
    question_id         INT                 NOT NULL,
    -- MCQ Answer
    selected_option     ENUM('A','B','C','D') DEFAULT NULL,
    -- Subjective Answer
    answer_text         TEXT                DEFAULT NULL,
    -- Scoring
    marks_awarded       DECIMAL(5,2)        DEFAULT NULL,
    is_correct          BOOLEAN             DEFAULT NULL,
    -- AI Evaluation (for subjective)
    ai_score            DECIMAL(5,2)        DEFAULT NULL,
    ai_explanation      TEXT                DEFAULT NULL,
    ai_feedback         TEXT                DEFAULT NULL,
    -- Timing
    answered_at         DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_updated        DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uq_answer (attempt_id, question_id),
    INDEX idx_answers_attempt (attempt_id),
    INDEX idx_answers_question (question_id),
    FOREIGN KEY (attempt_id) REFERENCES attempts(id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES question_bank(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 13: results
-- Final computed result for each attempt
-- ============================================================
CREATE TABLE IF NOT EXISTS results (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    attempt_id          INT                 NOT NULL UNIQUE,
    student_id          INT                 NOT NULL,
    exam_id             INT                 NOT NULL,
    -- Scores
    total_marks         DECIMAL(7,2)        NOT NULL,
    obtained_marks      DECIMAL(7,2)        NOT NULL,
    mcq_marks           DECIMAL(7,2)        NOT NULL DEFAULT 0.00,
    subjective_marks    DECIMAL(7,2)        NOT NULL DEFAULT 0.00,
    negative_marks      DECIMAL(7,2)        NOT NULL DEFAULT 0.00,
    percentage          DECIMAL(5,2)        NOT NULL,
    grade               VARCHAR(5)          DEFAULT NULL,
    rank_in_exam        INT                 DEFAULT NULL,
    is_passed           BOOLEAN             NOT NULL DEFAULT FALSE,
    -- Statistics
    correct_answers     INT                 NOT NULL DEFAULT 0,
    wrong_answers       INT                 NOT NULL DEFAULT 0,
    unattempted         INT                 NOT NULL DEFAULT 0,
    time_taken_seconds  INT                 DEFAULT NULL,
    -- AI Report
    ai_report_generated BOOLEAN             NOT NULL DEFAULT FALSE,
    published           BOOLEAN             NOT NULL DEFAULT FALSE,
    created_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_results_student (student_id),
    INDEX idx_results_exam (exam_id),
    FOREIGN KEY (attempt_id) REFERENCES attempts(id) ON DELETE CASCADE,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (exam_id) REFERENCES exams(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 14: feedback_reports
-- AI-generated personalized feedback for each student result
-- ============================================================
CREATE TABLE IF NOT EXISTS feedback_reports (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    result_id           INT                 NOT NULL UNIQUE,
    student_id          INT                 NOT NULL,
    exam_id             INT                 NOT NULL,
    -- AI Generated Content
    overall_feedback    TEXT                DEFAULT NULL,
    strengths           TEXT                DEFAULT NULL,
    weak_areas          TEXT                DEFAULT NULL,
    recommendations     TEXT                DEFAULT NULL,
    topic_wise_analysis TEXT                DEFAULT NULL,
    study_plan          TEXT                DEFAULT NULL,
    -- Metadata
    model_used          VARCHAR(100)        DEFAULT NULL,
    generated_at        DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_feedback_student (student_id),
    INDEX idx_feedback_exam (exam_id),
    FOREIGN KEY (result_id) REFERENCES results(id) ON DELETE CASCADE,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (exam_id) REFERENCES exams(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 15: activity_logs
-- System-wide audit trail
-- ============================================================
CREATE TABLE IF NOT EXISTS activity_logs (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT                 DEFAULT NULL,
    action          VARCHAR(100)        NOT NULL,
    entity_type     VARCHAR(50)         DEFAULT NULL,
    entity_id       INT                 DEFAULT NULL,
    description     TEXT                DEFAULT NULL,
    ip_address      VARCHAR(45)         DEFAULT NULL,
    user_agent      VARCHAR(500)        DEFAULT NULL,
    status          ENUM('success','failure','warning') NOT NULL DEFAULT 'success',
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_logs_user (user_id),
    INDEX idx_logs_action (action),
    INDEX idx_logs_created (created_at),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 16: notifications
-- In-app notification system
-- ============================================================
CREATE TABLE IF NOT EXISTS notifications (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT                 NOT NULL,
    title           VARCHAR(300)        NOT NULL,
    message         TEXT                NOT NULL,
    type            ENUM('info','success','warning','error','exam') NOT NULL DEFAULT 'info',
    is_read         BOOLEAN             NOT NULL DEFAULT FALSE,
    link            VARCHAR(500)        DEFAULT NULL,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_notif_user (user_id),
    INDEX idx_notif_read (is_read),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- TABLE 17: refresh_tokens
-- JWT refresh token management
-- ============================================================
CREATE TABLE IF NOT EXISTS refresh_tokens (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    user_id         INT                 NOT NULL,
    token           VARCHAR(500)        NOT NULL UNIQUE,
    expires_at      DATETIME            NOT NULL,
    is_revoked      BOOLEAN             NOT NULL DEFAULT FALSE,
    created_at      DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_rt_user (user_id),
    INDEX idx_rt_token (token(255)),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- ============================================================
-- SEED DATA: Default Admin User
-- Password: Admin@123 (bcrypt hashed)
-- ============================================================
INSERT INTO users (full_name, email, hashed_password, role, is_active, is_verified)
VALUES (
    'System Administrator',
    'admin@examportal.com',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY4cDJCbVrNuoHm',
    'admin',
    TRUE,
    TRUE
);

-- ============================================================
-- VIEWS for common queries
-- ============================================================

CREATE OR REPLACE VIEW v_exam_summary AS
SELECT
    e.id,
    e.title,
    e.status,
    e.start_datetime,
    e.end_datetime,
    e.duration_minutes,
    e.total_marks,
    e.passing_marks,
    s.name AS subject_name,
    s.code AS subject_code,
    c.name AS course_name,
    u.full_name AS created_by_name,
    COUNT(DISTINCT ee.student_id) AS enrolled_students,
    COUNT(DISTINCT a.id) AS total_attempts
FROM exams e
JOIN subjects s ON e.subject_id = s.id
JOIN courses c ON s.course_id = c.id
JOIN users u ON e.created_by = u.id
LEFT JOIN exam_enrollments ee ON e.id = ee.exam_id
LEFT JOIN attempts a ON e.id = a.exam_id AND a.status IN ('submitted','auto_submitted')
GROUP BY e.id;

CREATE OR REPLACE VIEW v_student_result_summary AS
SELECT
    r.id,
    r.student_id,
    r.exam_id,
    u.full_name AS student_name,
    u.email AS student_email,
    sp.roll_number,
    e.title AS exam_title,
    s.name AS subject_name,
    r.total_marks,
    r.obtained_marks,
    r.percentage,
    r.grade,
    r.rank_in_exam,
    r.is_passed,
    r.correct_answers,
    r.wrong_answers,
    r.unattempted,
    r.created_at AS result_date
FROM results r
JOIN users u ON r.student_id = u.id
JOIN student_profiles sp ON u.id = sp.user_id
JOIN exams e ON r.exam_id = e.id
JOIN subjects s ON e.subject_id = s.id;

