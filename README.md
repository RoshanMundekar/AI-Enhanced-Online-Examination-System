# AI-Enhanced Online Examination System

A full-stack web application for conducting online examinations with AI-powered question generation, automated answer evaluation, and personalized student feedback. Built with FastAPI and Groq/Llama 3.3 as an MCA Final Year Project.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Setup & Installation](#setup--installation)
- [Environment Variables](#environment-variables)
- [Running the Application](#running-the-application)
- [User Roles & Workflows](#user-roles--workflows)
- [API Reference](#api-reference)
- [AI Features](#ai-features)
- [Proctoring System](#proctoring-system)
- [Screenshots / Page Routes](#page-routes)

---

## Features

### Core
- **Three-role system** — Admin, Teacher, Student with role-based access control
- **JWT authentication** — access + refresh token rotation, stored in httpOnly cookies
- **Server-rendered UI** — Jinja2 templates with Bootstrap 5, no frontend build step
- **REST API** — all data operations available as JSON endpoints under `/api/*`

### Admin
- Dashboard with system-wide statistics (users, exams, attempts, average scores)
- Create and manage **Courses** and **Subjects**
- Manage **Users** — create accounts, activate/deactivate, filter by role
- View **Activity Logs** — full audit trail of all system events

### Teacher
- Create exams with full scheduling, marks, and proctoring configuration
- **3-step exam workflow** — Create → Add Questions → Publish
- **Question Bank** — write questions manually (MCQ / Subjective) or generate with AI
- Add questions to an exam by selecting from the bank with filters
- View per-exam results with ranked leaderboard, pass/fail stats, average score
- Trigger **AI evaluation** of all subjective answers for an exam

### Student
- Dashboard with enrolled exams, completion stats, pass/fail chart
- **Browse all published exams** and self-enroll
- Take proctored exams — timer, fullscreen, tab-switch detection, auto-save
- View results with score breakdown (MCQ marks, subjective marks, negative marks)
- Request **AI-generated personalized feedback** for each result

### AI (Groq / Llama 3.3 70B)
- Generate MCQ questions with 4 options and a correct answer
- Generate subjective questions with model answers and keywords
- Evaluate subjective answers with scoring and explanation
- Generate personalized feedback reports (strengths, weak areas, study plan)

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12 |
| Framework | FastAPI 0.115 |
| Server | Uvicorn (ASGI) |
| ORM | SQLAlchemy 2.0 |
| Database | MySQL 8 |
| Templates | Jinja2 3.1 |
| Frontend | Bootstrap 5.3, Bootstrap Icons, Chart.js |
| Auth | python-jose (JWT), passlib/bcrypt |
| AI | Groq SDK 0.13 — Llama 3.3 70B Versatile |
| PDF | ReportLab 4.2, FPDF2 2.8 |
| Validation | Pydantic v2, pydantic-settings |
| Email | fastapi-mail |
| Testing | pytest, pytest-asyncio |

---

## Project Structure

```
AI_Enhanced_Online_Examination_System/
│
├── app/
│   ├── main.py                  # FastAPI app, middleware, exception handlers
│   ├── config.py                # Settings loaded from .env via pydantic-settings
│   ├── database.py              # SQLAlchemy engine, session, Base
│   │
│   ├── models/                  # SQLAlchemy ORM models
│   │   ├── user.py              # User, UserRole enum
│   │   ├── course.py            # Course
│   │   ├── subject.py           # Subject
│   │   ├── question_bank.py     # QuestionBank (MCQ/Subjective/TrueFalse)
│   │   ├── exam.py              # Exam, ExamStatus enum
│   │   ├── exam_question.py     # ExamQuestion (exam ↔ question join)
│   │   ├── exam_enrollment.py   # ExamEnrollment (exam ↔ student join)
│   │   ├── attempt.py           # Attempt, AttemptStatus enum
│   │   ├── answer.py            # Answer (per question per attempt)
│   │   ├── result.py            # Result (computed after submission)
│   │   ├── feedback_report.py   # AI feedback report per result
│   │   ├── activity_log.py      # ActivityLog, LogStatus enum
│   │   ├── notification.py      # Notification
│   │   ├── refresh_token.py     # RefreshToken (for token rotation)
│   │   ├── teacher_profile.py   # TeacherProfile
│   │   └── student_profile.py   # StudentProfile (roll number, course)
│   │
│   ├── schemas/                 # Pydantic request/response schemas
│   │   ├── auth.py              # UserRegister, UserLogin, TokenResponse
│   │   ├── exam.py              # ExamCreate, ExamUpdate, QuestionBankCreate, ...
│   │   └── course.py            # CourseCreate, SubjectCreate, ...
│   │
│   ├── routers/                 # FastAPI routers
│   │   ├── auth.py              # POST /api/auth/register|login|logout|refresh|me
│   │   ├── admin.py             # /api/admin/* — users, courses, subjects, stats, logs
│   │   ├── teacher.py           # /api/teacher/* — exams, questions, AI, results
│   │   ├── student.py           # /api/student/* — exams, attempt, answers, results
│   │   ├── reports.py           # /api/reports/* — PDF report generation
│   │   └── pages.py             # All HTML page routes (server-rendered UI)
│   │
│   ├── services/                # Business logic layer
│   │   ├── auth_service.py      # register_user, login_user, logout, refresh
│   │   ├── exam_service.py      # create_exam, publish_exam, start_attempt, submit
│   │   └── report_service.py    # PDF generation for results
│   │
│   ├── ai_engine/               # Groq AI integration
│   │   ├── groq_client.py       # Groq client wrapper
│   │   ├── question_generator.py# generate_mcq_questions, generate_subjective_questions
│   │   └── answer_evaluator.py  # evaluate_subjective_answer, generate_personalized_feedback
│   │
│   ├── utils/
│   │   ├── security.py          # JWT create/decode, password hash/verify, calculate_grade
│   │   ├── dependencies.py      # FastAPI dependencies — get_current_user, require_role
│   │   └── helpers.py           # get_client_ip, misc helpers
│   │
│   ├── templates/               # Jinja2 HTML templates
│   │   ├── shared/              # base.html, dashboard_base.html, 404/403/500
│   │   ├── auth/                # login.html, register.html
│   │   ├── admin/               # dashboard, users, courses, subjects, activity_logs
│   │   ├── teacher/             # dashboard, exams, exam_manage, exam_results,
│   │   │                        # create_exam, questions
│   │   └── student/             # dashboard, exams, exam_attempt, results, result_detail
│   │
│   └── static/
│       ├── css/main.css
│       └── js/main.js           # apiFetch, showToast, sidebar toggle, helpers
│
├── database/
│   └── setup.py                 # Creates all tables + default admin account
│
├── tests/
│   ├── test_auth.py
│   └── test_security.py
│
├── run.py                       # Entry point — uvicorn with hot-reload
├── requirements.txt
├── .env.example
└── README.md
```

---

## Database Schema

```
users ──────────────── courses ──── subjects
  │                                   │
  ├── teacher_profiles                 ├── teacher_subjects
  ├── student_profiles ─── course_id  │
  │                                   │
  ├── question_bank ──────────────────┘
  │     (subject_id, created_by)
  │
  ├── exams ──────── exam_questions ── question_bank
  │     │                 (marks per question)
  │     ├── exam_enrollments ── users (students)
  │     └── attempts ─────────── users (students)
  │             │
  │             └── answers
  │                   │
  │                   └── results ── feedback_reports
  │
  ├── activity_logs
  ├── notifications
  └── refresh_tokens
```

**Key relationships:**
- A `Course` has many `Subject`s
- A `Subject` has many `QuestionBank` entries
- An `Exam` belongs to a `Subject` and has many `ExamQuestion`s (linking to `QuestionBank`)
- A student must have an `ExamEnrollment` to take an `Exam`
- Each `Attempt` produces one `Result`; results with subjective questions can have a `FeedbackReport`

---

## Setup & Installation

### Prerequisites
- Python 3.12
- MySQL 8.0
- A [Groq API key](https://console.groq.com) (free tier available)

### 1. Clone & create virtual environment

```bash
git clone <repo-url>
cd AI_Enhanced_Online_Examination_System

python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the MySQL database

```sql
CREATE DATABASE ai_exam_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 4. Configure environment

```bash
copy .env.example .env   # Windows
cp .env.example .env     # macOS/Linux
```

Edit `.env` and fill in your values (see [Environment Variables](#environment-variables) below).

### 5. Initialize database tables and default admin

```bash
python database/setup.py
```

This creates all tables and a default admin account:
- **Email:** `admin@examportal.com`
- **Password:** `Admin@123`

> Change the admin password immediately after first login.

---

## Environment Variables

| Variable | Description | Example |
|---|---|---|
| `SECRET_KEY` | Session secret (min 32 chars) | `your-secret-key-here` |
| `DB_HOST` | MySQL host | `localhost` |
| `DB_PORT` | MySQL port | `3306` |
| `DB_NAME` | Database name | `ai_exam_system` |
| `DB_USER` | MySQL username | `root` |
| `DB_PASSWORD` | MySQL password | `yourpassword` |
| `DATABASE_URL` | Full SQLAlchemy URL | `mysql+pymysql://root:pass@localhost:3306/ai_exam_system` |
| `JWT_SECRET_KEY` | JWT signing key (min 32 chars) | `your-jwt-secret` |
| `JWT_ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token TTL | `60` |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Refresh token TTL | `7` |
| `GROQ_API_KEY` | Groq API key | `gsk_xxxx` |
| `GROQ_MODEL` | Groq model ID | `llama-3.3-70b-versatile` |
| `GROQ_MAX_TOKENS` | Max tokens per AI call | `4096` |
| `GROQ_TEMPERATURE` | AI creativity (0.0–1.0) | `0.7` |
| `DEBUG` | Enable debug mode | `True` |
| `HOST` | Server host | `127.0.0.1` |
| `PORT` | Server port | `8000` |

---

## Running the Application

```bash
python run.py
```

The server starts at `http://127.0.0.1:8000`

- **API docs (Swagger):** `http://127.0.0.1:8000/api/docs` *(DEBUG mode only)*
- **ReDoc:** `http://127.0.0.1:8000/api/redoc` *(DEBUG mode only)*
- **Health check:** `http://127.0.0.1:8000/health`

---

## User Roles & Workflows

### Admin

1. Log in at `/login` → redirected to `/admin/dashboard`
2. **Manage Courses** (`/admin/courses`) — add courses (e.g., MCA, BCA)
3. **Manage Subjects** (`/admin/subjects`) — add subjects linked to a course
4. **Manage Users** (`/admin/users`) — create teacher/student accounts, activate/deactivate
5. **Activity Logs** (`/admin/activity-logs`) — view audit trail

### Teacher

1. Log in → `/teacher/dashboard`
2. **Question Bank** (`/teacher/questions`)
   - Write questions manually (MCQ or Subjective)
   - Or click **AI Generate** → enter topic, type, difficulty, count → Groq generates and saves them
3. **Create Exam** (`/teacher/exams/create`) — fill title, subject, schedule, marks, proctoring settings
4. **Manage Exam** (`/teacher/exams/{id}/manage`) — auto-redirected after creation
   - Pick questions from bank (filter by subject/type), select with checkboxes, click Add
   - Create more questions inline with the pencil/robot buttons
   - Click **Publish** when ready
5. **Results** (`/teacher/exams/{id}/results`) — view ranked leaderboard, run AI evaluation of subjective answers

### Student

1. Log in → `/student/dashboard`
2. **Browse Exams** (`/student/exams` → Browse All tab) — see all published exams, click Enroll
3. **Available Now tab** — see exams open right now, click Start Exam
4. **Exam Attempt** (`/student/exams/{id}/attempt`)
   - Answers auto-saved every 30 seconds
   - Timer counts down; exam auto-submits on expiry
   - Tab switches tracked; exam terminates at the configured limit
5. **Results** (`/student/results`) — view scores, grade, pass/fail
6. **Result Detail** (`/student/results/{id}`) — full breakdown + request AI feedback

### Password Policy

Passwords must be at least 8 characters and contain:
- One uppercase letter (A–Z)
- One digit (0–9)
- One special character (`!@#$%^&*(),.?":{}|<>`)

### Grading Scale

| Grade | Percentage |
|---|---|
| A+ | 90% and above |
| A | 80–89% |
| B+ | 70–79% |
| B | 60–69% |
| C | 50–59% |
| D | 40–49% |
| F | Below 40% |

---

## API Reference

All endpoints require a valid JWT — sent automatically via the `access_token` httpOnly cookie (browser) or `Authorization: Bearer <token>` header (API clients).

### Authentication — `/api/auth`

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login, get tokens + set cookie |
| POST | `/api/auth/logout` | Revoke refresh token, clear cookies |
| POST | `/api/auth/refresh` | Issue new access token |
| GET | `/api/auth/me` | Get current user profile |

### Admin — `/api/admin`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/admin/dashboard/stats` | System-wide statistics |
| GET/POST | `/api/admin/courses` | List / create courses |
| PUT | `/api/admin/courses/{id}` | Update course |
| GET/POST | `/api/admin/subjects` | List / create subjects |
| PUT | `/api/admin/subjects/{id}` | Update subject |
| GET | `/api/admin/users` | List users (filter by role) |
| PATCH | `/api/admin/users/{id}/toggle-active` | Activate/deactivate user |
| GET | `/api/admin/activity-logs` | Recent activity logs |

### Teacher — `/api/teacher`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/teacher/dashboard/stats` | Teacher dashboard data |
| GET/POST | `/api/teacher/exams` | List / create exams |
| GET/PUT | `/api/teacher/exams/{id}` | Get / update exam |
| DELETE | `/api/teacher/exams/{id}` | Delete draft exam |
| POST | `/api/teacher/exams/{id}/publish` | Publish exam (needs ≥1 question) |
| GET/POST | `/api/teacher/exams/{id}/questions` | List / add questions to exam |
| DELETE | `/api/teacher/exams/{id}/questions/{eq_id}` | Remove question from exam |
| GET | `/api/teacher/exams/{id}/results` | Results leaderboard |
| POST | `/api/teacher/exams/{id}/evaluate-subjective` | AI-evaluate all subjective answers |
| POST | `/api/teacher/exams/{id}/enroll-all-students` | Bulk-enroll course students |
| GET/POST | `/api/teacher/questions` | List / create questions |
| DELETE | `/api/teacher/questions/{id}` | Soft-delete question |
| POST | `/api/teacher/ai/generate-questions` | AI question generation |

### Student — `/api/student`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/student/dashboard` | Student stats + upcoming exams |
| GET | `/api/student/exams/available` | Enrolled exams with availability status |
| GET | `/api/student/exams/browse` | All published exams with enrollment status |
| POST | `/api/student/exams/{id}/enroll` | Self-enroll in an exam |
| POST | `/api/student/exams/{id}/start` | Start or resume an attempt |
| POST | `/api/student/attempts/{id}/save-answer` | Auto-save an answer |
| POST | `/api/student/attempts/{id}/submit` | Submit exam |
| POST | `/api/student/attempts/{id}/tab-switch` | Record tab switch event |
| GET | `/api/student/results` | All published results |
| GET | `/api/student/results/{id}` | Detailed result |
| POST | `/api/student/results/{id}/generate-feedback` | Generate AI feedback report |

---

## AI Features

### Question Generation

Call `POST /api/teacher/ai/generate-questions` with:

```json
{
  "subject_id": 1,
  "topic": "Binary Search Trees",
  "question_type": "mcq",
  "difficulty": "medium",
  "count": 5,
  "marks_per_question": 1.0
}
```

The AI generates structured questions with 4 options and the correct answer, saves them to the question bank, and returns them immediately.

**Supported types:** `mcq`, `subjective`  
**Supported difficulties:** `easy`, `medium`, `hard`  
**Max count:** 20 per request

### Answer Evaluation

After students submit an exam, teachers trigger `POST /api/teacher/exams/{id}/evaluate-subjective`. The AI:

1. Reads the question, model answer, and keywords
2. Reads the student's answer
3. Returns a score (0 to max marks), explanation, and feedback
4. Updates the result's obtained marks and grade

### Personalized Feedback

Students call `POST /api/student/results/{id}/generate-feedback`. The AI generates:

- **Overall feedback** — summary of performance
- **Strengths** — topics/skills the student did well on
- **Weak areas** — topics needing improvement
- **Recommendations** — actionable study tips
- **Study plan** — suggested preparation steps

---

## Proctoring System

Each exam can be configured with:

| Setting | Default | Description |
|---|---|---|
| `tab_switch_limit` | 3 | Exam auto-terminates after this many tab switches |
| `fullscreen_required` | Yes | Browser must be in fullscreen during exam |
| `webcam_required` | No | Webcam access (optional) |
| `shuffle_questions` | Yes | Question order randomized per student |
| `shuffle_options` | Yes | MCQ option order randomized |
| `allow_review` | Yes | Student can revisit questions |
| `negative_marking` | No | Deduct marks for wrong MCQ answers |
| `negative_marks_per_q` | 0.25 | Deduction per wrong answer |
| `duration_minutes` | 60 | Exam auto-submits when timer hits 0 |

Auto-save runs every 30 seconds and on every answer change, ensuring no answer is lost on accidental navigation.

---

## Page Routes

| URL | Role | Description |
|---|---|---|
| `/` | Any | Redirects to role dashboard or login |
| `/login` | Guest | Login page |
| `/register` | Guest | Registration page |
| `/logout` | Any | Clears session, redirects to login |
| `/admin/dashboard` | Admin | System stats and quick actions |
| `/admin/users` | Admin | User list with role filter |
| `/admin/courses` | Admin | Course management |
| `/admin/subjects` | Admin | Subject management |
| `/admin/activity-logs` | Admin | Audit log viewer |
| `/teacher/dashboard` | Teacher | Stats + recent exams |
| `/teacher/exams` | Teacher | All exams list |
| `/teacher/exams/create` | Teacher | Create new exam (Step 1) |
| `/teacher/exams/{id}/manage` | Teacher | Add questions + publish (Steps 2–3) |
| `/teacher/exams/{id}/results` | Teacher | Results leaderboard |
| `/teacher/questions` | Teacher | Question bank + AI generator |
| `/student/dashboard` | Student | Stats + upcoming exams |
| `/student/exams` | Student | Browse, enroll, start exams |
| `/student/exams/{id}/attempt` | Student | Live exam interface |
| `/student/results` | Student | All results |
| `/student/results/{id}` | Student | Detailed result + AI feedback |

---

## Default Credentials

| Role | Email | Password |
|---|---|---|
| Admin | `admin@examportal.com` | `Admin@123` |

Create teacher and student accounts from the Admin → Manage Users page, or via the `/register` page.

---

| Login Page | Admin Dashboard |
|:---:|:---:|
| ![Login Page](docs/Images/Screenshot%20(64).png) | ![Admin Dashboard](docs/Images/Screenshot%20(65).png) |

| Teacher Dashboard | Student Dashboard |
|:---:|:---:|
| ![Teacher Dashboard](docs/Images/Screenshot%20(66).png) | ![Student Dashboard](docs/Images/Screenshot%20(67).png) |

| Exam Management | Question Bank |
|:---:|:---:|
| ![Exam Management](docs/Images/Screenshot%20(68).png) | ![Question Bank](docs/Images/Screenshot%20(69).png) |

| AI Evaluation | Results Dashboard |
|:---:|:---:|
| ![AI Evaluation](docs/Images/Screenshot%20(70).png) | ![Results Dashboard](docs/Images/Screenshot%20(71).png) |

| Screenshot 72 | Screenshot 73 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(72).png) | ![](docs/Images/Screenshot%20(73).png) |

| Screenshot 74 | Screenshot 75 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(74).png) | ![](docs/Images/Screenshot%20(75).png) |

| Screenshot 76 | Screenshot 77 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(76).png) | ![](docs/Images/Screenshot%20(77).png) |

| Screenshot 78 | Screenshot 79 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(78).png) | ![](docs/Images/Screenshot%20(79).png) |

| Screenshot 80 | Screenshot 81 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(80).png) | ![](docs/Images/Screenshot%20(81).png) |

| Screenshot 82 | Screenshot 83 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(82).png) | ![](docs/Images/Screenshot%20(83).png) |

| Screenshot 84 | Screenshot 85 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(84).png) | ![](docs/Images/Screenshot%20(85).png) |

| Screenshot 86 | Screenshot 87 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(86).png) | ![](docs/Images/Screenshot%20(87).png) |

| Screenshot 88 | Screenshot 89 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(88).png) | ![](docs/Images/Screenshot%20(89).png) |

| Screenshot 90 | Screenshot 91 |
|:---:|:---:|
| ![](docs/Images/Screenshot%20(90).png) | ![](docs/Images/Screenshot%20(91).png) |

## License

This project was developed as an MCA Final Year Project. All rights reserved.
