# Architecture Diagrams — AI-Enhanced Online Examination System

---

## 1. Level 0 DFD (Context Diagram)

```mermaid
flowchart TD
    Admin(["👤 Admin"])
    Teacher(["👤 Teacher"])
    Student(["👤 Student"])
    GroqAI(["🤖 Groq AI"])

    System[["⬛ AI-Enhanced\nOnline Examination\nSystem"]]

    Admin -->|"Manage users, courses, subjects"| System
    System -->|"Dashboard stats, activity logs, reports"| Admin

    Teacher -->|"Create exams, add questions, request AI generation"| System
    System -->|"Exam results, AI evaluations, leaderboard"| Teacher

    Student -->|"Enroll, take exams, submit answers"| System
    System -->|"Results, grades, AI feedback, PDF report"| Student

    System -->|"Question gen requests, answer evaluation"| GroqAI
    GroqAI -->|"Generated questions, scores, personalized feedback"| System
```

---

## 2. Level 1 DFD

```mermaid
flowchart TD
    Admin(["Admin"])
    Teacher(["Teacher"])
    Student(["Student"])
    GroqAI(["Groq AI API"])

    P1["P1\nAuthentication &\nAuthorization"]
    P2["P2\nUser & Course\nManagement"]
    P3["P3\nExam\nManagement"]
    P4["P4\nQuestion Bank\nManagement"]
    P5["P5\nExam Attempt &\nProctoring"]
    P6["P6\nAI Processing\nEngine"]
    P7["P7\nResults &\nReports"]

    DS1[("DS1\nUsers")]
    DS2[("DS2\nCourses / Subjects")]
    DS3[("DS3\nExams")]
    DS4[("DS4\nQuestion Bank")]
    DS5[("DS5\nAttempts / Answers")]
    DS6[("DS6\nResults / Feedback")]

    Admin -->|"Credentials"| P1
    Teacher -->|"Credentials"| P1
    Student -->|"Credentials"| P1
    P1 <-->|"User records, refresh tokens"| DS1

    Admin -->|"Manage users, courses, subjects"| P2
    P2 <-->|"Read / Write"| DS1
    P2 <-->|"Read / Write"| DS2

    Teacher -->|"Exam config, publish"| P3
    P3 <-->|"Exam records"| DS3
    P3 <-->|"Subject / Course data"| DS2

    Teacher -->|"Question data, AI generate request"| P4
    P4 -->|"AI generation request"| P6
    P4 <-->|"Question records"| DS4

    Student -->|"Answers, tab-switch events"| P5
    P5 <-->|"Attempt / Answer records"| DS5
    P5 <-->|"Exam config, questions"| DS3
    P5 <-->|"Question data"| DS4
    P5 -->|"Subjective answers on submit"| P6

    Teacher -->|"Trigger bulk evaluation"| P6
    P6 <-->|"API calls (generate / evaluate)"| GroqAI
    P6 -->|"Scores, feedback reports"| DS6

    P5 -->|"Submission data"| P7
    Student -->|"PDF / feedback request"| P7
    P7 <-->|"Result / feedback records"| DS6
    P7 -->|"PDF bytes, AI report"| Student
    P7 -->|"Leaderboard, analytics"| Teacher
```

---

## 3. Activity Diagram — Student Exam Flow

```mermaid
flowchart TD
    Start([Start]) --> Login["Login with Email & Password"]
    Login --> CheckAuth{JWT Valid?}
    CheckAuth -->|No| Login
    CheckAuth -->|Yes| Dashboard["Student Dashboard"]

    Dashboard --> BrowseExams["Browse Available Exams"]
    BrowseExams --> Enroll["Enroll in Exam"]
    Enroll --> ExamTime{Exam Window\nOpen?}
    ExamTime -->|No| WaitNotice["Wait — Exam Not Started Yet"]
    WaitNotice --> ExamTime
    ExamTime -->|Yes| StartAttempt["Start Exam Attempt"]

    StartAttempt --> Fullscreen["Enter Fullscreen Mode"]
    Fullscreen --> LoadQs["Load Questions & Start Timer"]
    LoadQs --> AnswerQ["Answer Current Question"]
    AnswerQ --> AutoSave["Auto-Save Answer Every 30s"]

    AutoSave --> TabDetect{Tab Switch\nDetected?}
    TabDetect -->|Yes| RecordSwitch["Record Tab Switch Event"]
    RecordSwitch --> LimitCheck{Limit\nExceeded?}
    LimitCheck -->|Yes| AutoTerminate["Auto-Terminate Attempt"]
    LimitCheck -->|No| MoreQs

    TabDetect -->|No| MoreQs{More\nQuestions?}
    MoreQs -->|Yes| AnswerQ
    MoreQs -->|No| Review["Review All Answers"]

    Review --> TimerCheck{Timer\nExpired?}
    TimerCheck -->|Yes| AutoSubmit["Auto-Submit Exam"]
    TimerCheck -->|No| ManualSubmit["Manually Submit Exam"]

    AutoTerminate --> CalcMCQ
    AutoSubmit --> CalcMCQ
    ManualSubmit --> CalcMCQ["Calculate MCQ Marks Instantly"]

    CalcMCQ --> HasSubj{Has Subjective\nQuestions?}
    HasSubj -->|Yes| AIEval["AI Evaluates Subjective Answers\n(Groq Llama 3.3 70B)"]
    AIEval --> GenResult
    HasSubj -->|No| GenResult["Generate Result\n(Grade, Rank, Pass/Fail)"]

    GenResult --> ViewResult["View Result & Grade"]
    ViewResult --> ReqFeedback["Request AI Personalized Feedback"]
    ReqFeedback --> GroqFeedback["Groq AI Generates\nStrengths, Weak Areas, Study Plan"]
    GroqFeedback --> ViewFeedback["View AI Feedback Report"]
    ViewFeedback --> DownloadPDF["Download PDF Result Report"]
    DownloadPDF --> End([End])
```

---

## 4. Class Diagram

```mermaid
classDiagram
    class User {
        +int id
        +str email
        +str full_name
        +str hashed_password
        +UserRole role
        +bool is_active
        +bool is_verified
        +datetime created_at
        +datetime updated_at
    }

    class UserRole {
        <<enumeration>>
        admin
        teacher
        student
    }

    class TeacherProfile {
        +int id
        +int user_id
        +str employee_id
        +str department
        +str qualification
        +str specialization
        +date joining_date
    }

    class StudentProfile {
        +int id
        +int user_id
        +str roll_number
        +int course_id
        +int semester
        +int batch_year
        +str section
    }

    class Course {
        +int id
        +str name
        +str code
        +str description
        +int duration_years
        +int created_by
        +datetime created_at
    }

    class Subject {
        +int id
        +str name
        +str code
        +int course_id
        +int semester
        +float credits
        +int created_by
        +datetime created_at
    }

    class TeacherSubject {
        +int id
        +int teacher_id
        +int subject_id
        +datetime assigned_at
    }

    class QuestionBank {
        +int id
        +str question_text
        +QuestionType question_type
        +Difficulty difficulty
        +float marks
        +int subject_id
        +str option_a
        +str option_b
        +str option_c
        +str option_d
        +str correct_option
        +str model_answer
        +str keywords
        +str topic
        +bool is_ai_generated
        +int created_by
        +datetime created_at
    }

    class QuestionType {
        <<enumeration>>
        mcq
        subjective
        true_false
    }

    class Difficulty {
        <<enumeration>>
        easy
        medium
        hard
    }

    class Exam {
        +int id
        +str title
        +str description
        +int subject_id
        +int created_by
        +datetime start_datetime
        +datetime end_datetime
        +int duration_minutes
        +float total_marks
        +float passing_marks
        +ExamStatus status
        +int tab_switch_limit
        +bool fullscreen_required
        +bool shuffle_questions
        +bool shuffle_options
        +bool negative_marking
        +float negative_marks_per_wrong
        +datetime created_at
    }

    class ExamStatus {
        <<enumeration>>
        draft
        published
        active
        completed
        cancelled
    }

    class ExamQuestion {
        +int id
        +int exam_id
        +int question_id
        +int order_number
        +float marks
    }

    class ExamEnrollment {
        +int id
        +int exam_id
        +int student_id
        +datetime enrolled_at
    }

    class Attempt {
        +int id
        +int exam_id
        +int student_id
        +datetime started_at
        +datetime submitted_at
        +AttemptStatus status
        +int tab_switch_count
        +float obtained_marks
        +float percentage
        +bool ai_evaluated
    }

    class AttemptStatus {
        <<enumeration>>
        in_progress
        submitted
        auto_submitted
        terminated
    }

    class Answer {
        +int id
        +int attempt_id
        +int question_id
        +str selected_option
        +str answer_text
        +float marks_awarded
        +bool is_correct
        +float ai_score
        +str ai_explanation
        +str ai_feedback
    }

    class Result {
        +int id
        +int attempt_id
        +int student_id
        +int exam_id
        +float total_marks
        +float obtained_marks
        +float mcq_marks
        +float subjective_marks
        +float negative_marks
        +float percentage
        +str grade
        +int rank_in_exam
        +bool is_passed
        +int correct_answers
        +int wrong_answers
        +int unattempted
        +int time_taken_seconds
        +bool ai_report_generated
        +bool published
        +datetime created_at
    }

    class FeedbackReport {
        +int id
        +int result_id
        +int student_id
        +int exam_id
        +str overall_feedback
        +str strengths
        +str weak_areas
        +str recommendations
        +str topic_wise_analysis
        +str study_plan
        +str model_used
        +datetime generated_at
    }

    class ActivityLog {
        +int id
        +int user_id
        +str action
        +str entity_type
        +int entity_id
        +str description
        +str ip_address
        +str user_agent
        +str status
        +datetime created_at
    }

    class Notification {
        +int id
        +int user_id
        +str title
        +str message
        +str type
        +bool is_read
        +str link
        +datetime created_at
    }

    class RefreshToken {
        +int id
        +int user_id
        +str token
        +datetime expires_at
        +bool is_revoked
        +datetime created_at
    }

    User "1" --> "0..1" TeacherProfile : has
    User "1" --> "0..1" StudentProfile : has
    User "1" --> "0..*" ActivityLog : generates
    User "1" --> "0..*" Notification : receives
    User "1" --> "0..*" RefreshToken : owns
    User "1" --> "0..*" Course : creates
    User "1" --> "0..*" Subject : creates
    User "1" --> "0..*" QuestionBank : creates
    User "1" --> "0..*" Exam : creates
    User "1" --> "0..*" ExamEnrollment : enrolls
    User "1" --> "0..*" Attempt : makes
    User "1" --> "0..*" Result : achieves
    User "1" --> "0..*" FeedbackReport : receives

    Course "1" --> "0..*" Subject : contains
    Course "1" --> "0..*" StudentProfile : enrolls

    Subject "1" --> "0..*" QuestionBank : has
    Subject "1" --> "0..*" Exam : has
    Subject "1" --> "0..*" TeacherSubject : assigned via

    TeacherProfile "1" --> "0..*" TeacherSubject : teaches

    Exam "1" --> "1..*" ExamQuestion : contains
    Exam "1" --> "0..*" ExamEnrollment : has
    Exam "1" --> "0..*" Attempt : has
    Exam "1" --> "0..*" Result : produces
    Exam "1" --> "0..*" FeedbackReport : generates

    QuestionBank "1" --> "0..*" ExamQuestion : used in
    QuestionBank "1" --> "0..*" Answer : answered by

    Attempt "1" --> "0..*" Answer : contains
    Attempt "1" --> "0..1" Result : produces

    Result "1" --> "0..1" FeedbackReport : has

    User ..> UserRole : role
    QuestionBank ..> QuestionType : question_type
    QuestionBank ..> Difficulty : difficulty
    Exam ..> ExamStatus : status
    Attempt ..> AttemptStatus : status
```

---

## 5. ER Diagram

```mermaid
erDiagram
    USERS {
        int id PK
        varchar email UK
        varchar full_name
        varchar hashed_password
        enum role
        tinyint is_active
        tinyint is_verified
        datetime created_at
        datetime updated_at
    }

    TEACHER_PROFILES {
        int id PK
        int user_id FK
        varchar employee_id UK
        varchar department
        varchar qualification
        varchar specialization
        date joining_date
    }

    STUDENT_PROFILES {
        int id PK
        int user_id FK
        varchar roll_number UK
        int course_id FK
        int semester
        int batch_year
        varchar section
    }

    COURSES {
        int id PK
        varchar name
        varchar code UK
        text description
        int duration_years
        int created_by FK
        datetime created_at
    }

    SUBJECTS {
        int id PK
        varchar name
        varchar code UK
        int course_id FK
        int semester
        float credits
        int created_by FK
        datetime created_at
    }

    TEACHER_SUBJECTS {
        int id PK
        int teacher_id FK
        int subject_id FK
        datetime assigned_at
    }

    QUESTION_BANK {
        int id PK
        text question_text
        enum question_type
        enum difficulty
        float marks
        int subject_id FK
        varchar option_a
        varchar option_b
        varchar option_c
        varchar option_d
        varchar correct_option
        text model_answer
        text keywords
        varchar topic
        tinyint is_ai_generated
        int created_by FK
        datetime created_at
    }

    EXAMS {
        int id PK
        varchar title
        text description
        int subject_id FK
        int created_by FK
        datetime start_datetime
        datetime end_datetime
        int duration_minutes
        float total_marks
        float passing_marks
        enum status
        int tab_switch_limit
        tinyint fullscreen_required
        tinyint shuffle_questions
        tinyint shuffle_options
        tinyint negative_marking
        float negative_marks_per_wrong
        datetime created_at
    }

    EXAM_QUESTIONS {
        int id PK
        int exam_id FK
        int question_id FK
        int order_number
        float marks
    }

    EXAM_ENROLLMENTS {
        int id PK
        int exam_id FK
        int student_id FK
        datetime enrolled_at
    }

    ATTEMPTS {
        int id PK
        int exam_id FK
        int student_id FK
        datetime started_at
        datetime submitted_at
        enum status
        int tab_switch_count
        float obtained_marks
        float percentage
        tinyint ai_evaluated
    }

    ANSWERS {
        int id PK
        int attempt_id FK
        int question_id FK
        varchar selected_option
        text answer_text
        float marks_awarded
        tinyint is_correct
        float ai_score
        text ai_explanation
        text ai_feedback
    }

    RESULTS {
        int id PK
        int attempt_id FK
        int student_id FK
        int exam_id FK
        float total_marks
        float obtained_marks
        float mcq_marks
        float subjective_marks
        float negative_marks
        float percentage
        varchar grade
        int rank_in_exam
        tinyint is_passed
        int correct_answers
        int wrong_answers
        int unattempted
        int time_taken_seconds
        tinyint ai_report_generated
        tinyint published
        datetime created_at
    }

    FEEDBACK_REPORTS {
        int id PK
        int result_id FK
        int student_id FK
        int exam_id FK
        text overall_feedback
        text strengths
        text weak_areas
        text recommendations
        text topic_wise_analysis
        text study_plan
        varchar model_used
        datetime generated_at
    }

    ACTIVITY_LOGS {
        int id PK
        int user_id FK
        varchar action
        varchar entity_type
        int entity_id
        text description
        varchar ip_address
        varchar user_agent
        varchar status
        datetime created_at
    }

    NOTIFICATIONS {
        int id PK
        int user_id FK
        varchar title
        text message
        varchar type
        tinyint is_read
        varchar link
        datetime created_at
    }

    REFRESH_TOKENS {
        int id PK
        int user_id FK
        text token
        datetime expires_at
        tinyint is_revoked
        datetime created_at
    }

    USERS ||--o| TEACHER_PROFILES : "has"
    USERS ||--o| STUDENT_PROFILES : "has"
    USERS ||--o{ COURSES : "creates"
    USERS ||--o{ SUBJECTS : "creates"
    USERS ||--o{ QUESTION_BANK : "creates"
    USERS ||--o{ EXAMS : "creates"
    USERS ||--o{ ACTIVITY_LOGS : "generates"
    USERS ||--o{ NOTIFICATIONS : "receives"
    USERS ||--o{ REFRESH_TOKENS : "owns"
    USERS ||--o{ EXAM_ENROLLMENTS : "enrolls"
    USERS ||--o{ ATTEMPTS : "makes"
    USERS ||--o{ RESULTS : "achieves"
    USERS ||--o{ FEEDBACK_REPORTS : "receives"

    COURSES ||--o{ SUBJECTS : "contains"
    COURSES ||--o{ STUDENT_PROFILES : "enrolled in"

    SUBJECTS ||--o{ QUESTION_BANK : "has"
    SUBJECTS ||--o{ EXAMS : "has"
    SUBJECTS ||--o{ TEACHER_SUBJECTS : "assigned via"

    TEACHER_PROFILES ||--o{ TEACHER_SUBJECTS : "teaches"

    EXAMS ||--o{ EXAM_QUESTIONS : "contains"
    EXAMS ||--o{ EXAM_ENROLLMENTS : "has"
    EXAMS ||--o{ ATTEMPTS : "has"
    EXAMS ||--o{ RESULTS : "produces"
    EXAMS ||--o{ FEEDBACK_REPORTS : "generates"

    QUESTION_BANK ||--o{ EXAM_QUESTIONS : "used in"
    QUESTION_BANK ||--o{ ANSWERS : "answered by"

    ATTEMPTS ||--o{ ANSWERS : "contains"
    ATTEMPTS ||--|| RESULTS : "produces"

    RESULTS ||--o| FEEDBACK_REPORTS : "has"
```

---

## 6. Sequence Diagram — Exam Attempt Flow

```mermaid
sequenceDiagram
    actor Student
    participant Browser
    participant FastAPI
    participant AuthMW as Auth Middleware
    participant StudentRouter as Student Router
    participant ExamService as Exam Service
    participant MySQL
    participant GroqAI as Groq AI

    %% ── Page Load ──────────────────────────────────────
    Student->>Browser: Open exam page
    Browser->>FastAPI: GET /student/exams/{id}/attempt
    FastAPI->>AuthMW: Validate JWT (from cookie)
    AuthMW-->>FastAPI: User authenticated (role=student)
    FastAPI->>StudentRouter: Route to exam attempt page
    StudentRouter->>MySQL: Query exam, enrollment, existing attempt
    MySQL-->>StudentRouter: Return exam data
    StudentRouter-->>Browser: Render exam_attempt.html

    %% ── Start Attempt ───────────────────────────────────
    Student->>Browser: Click "Start Exam"
    Browser->>FastAPI: POST /api/student/exams/{id}/start
    FastAPI->>StudentRouter: start_exam_attempt()
    StudentRouter->>ExamService: start_exam_attempt(db, exam_id, student_id)
    ExamService->>MySQL: Verify enrollment & no active attempt
    ExamService->>MySQL: INSERT Attempt (status=in_progress)
    ExamService->>MySQL: Fetch questions (shuffle if configured)
    MySQL-->>ExamService: Questions list
    ExamService-->>Browser: {attempt_id, questions, remaining_seconds}
    Browser->>Browser: Start countdown timer & render questions

    %% ── Auto-save Loop ──────────────────────────────────
    loop Auto-save every 30 seconds
        Student->>Browser: Select / type answer
        Browser->>FastAPI: POST /api/student/attempts/{id}/save-answer
        FastAPI->>StudentRouter: save_answer()
        StudentRouter->>ExamService: save_answer(attempt_id, question_id, answer)
        ExamService->>MySQL: UPSERT Answer record
        MySQL-->>ExamService: Saved
        ExamService-->>Browser: 200 OK
    end

    %% ── Tab Switch Detection ────────────────────────────
    alt Tab switch detected
        Browser->>FastAPI: POST /api/student/attempts/{id}/tab-switch
        FastAPI->>ExamService: record_tab_switch(attempt_id)
        ExamService->>MySQL: INCREMENT tab_switch_count
        MySQL-->>ExamService: New count
        alt Limit exceeded
            ExamService->>ExamService: submit_exam(attempt_id, auto=True)
            ExamService->>MySQL: UPDATE Attempt (status=terminated)
            ExamService-->>Browser: {terminated: true}
            Browser->>Browser: Show termination notice
        else Within limit
            ExamService-->>Browser: {terminated: false, remaining: N}
            Browser->>Browser: Show warning toast
        end
    end

    %% ── Submit Exam ─────────────────────────────────────
    Student->>Browser: Click "Submit Exam"
    Browser->>FastAPI: POST /api/student/attempts/{id}/submit
    FastAPI->>StudentRouter: submit_exam()
    StudentRouter->>ExamService: submit_exam(attempt_id, student_id)
    ExamService->>MySQL: Fetch all saved answers
    ExamService->>ExamService: Calculate MCQ marks & apply negative marking
    ExamService->>MySQL: INSERT Result (grade, percentage, rank_in_exam)
    ExamService->>MySQL: UPDATE Attempt (status=submitted)
    ExamService-->>Browser: {result_id, percentage, grade, is_passed}
    Browser->>Student: Show result summary

    %% ── AI Subjective Evaluation (Teacher-triggered) ────
    Note over FastAPI,GroqAI: Teacher triggers subjective evaluation separately
    FastAPI->>GroqAI: evaluate_subjective_answer(question, model_answer, student_answer)
    GroqAI-->>FastAPI: {score, correctness, completeness, clarity, feedback}
    FastAPI->>MySQL: UPDATE Answer (ai_score, ai_feedback)
    FastAPI->>MySQL: UPDATE Result (subjective_marks, ai_evaluated=true)

    %% ── AI Feedback Generation ──────────────────────────
    Student->>Browser: Click "Generate AI Feedback"
    Browser->>FastAPI: POST /api/student/results/{id}/generate-feedback
    FastAPI->>MySQL: Fetch result + topic-wise performance
    FastAPI->>GroqAI: generate_personalized_feedback(student_data, topic_performance)
    GroqAI-->>FastAPI: {overall_feedback, strengths, weak_areas, study_plan, motivational_message}
    FastAPI->>MySQL: INSERT FeedbackReport
    FastAPI-->>Browser: 200 OK + feedback JSON
    Browser->>Student: Display AI Feedback Report

    %% ── PDF Download ────────────────────────────────────
    Student->>Browser: Click "Download PDF"
    Browser->>FastAPI: GET /api/reports/student/result/{id}/pdf
    FastAPI->>MySQL: Fetch Result + FeedbackReport
    FastAPI->>FastAPI: generate_result_pdf() via ReportLab
    FastAPI-->>Browser: PDF bytes (Content-Type: application/pdf)
    Browser->>Student: Download PDF report
```
