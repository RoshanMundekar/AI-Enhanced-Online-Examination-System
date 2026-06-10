# AI-Enhanced Online Examination System — Setup Guide

## MCA Final Year Project | Python 3.12 + FastAPI + MySQL 8 + Groq AI

---

## Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.12+ | Backend runtime |
| MySQL | 8.0+ | Primary database |
| pip | Latest | Package manager |
| Git | Any | Version control |
| VS Code | Any | Code editor |

---

## Step 1: Clone / Open the Project

```bash
# If you downloaded the ZIP, extract it to:
# C:\Users\HP\Desktop\AI_PROJECTS\AI_Enhanced_Online_Examination_System

cd "C:\Users\HP\Desktop\AI_PROJECTS\AI_Enhanced_Online_Examination_System"
```

---

## Step 2: Create Python Virtual Environment

```bash
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate

# Activate (Windows CMD)
venv\Scripts\activate.bat

# You should see (venv) prefix in terminal
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs: FastAPI, SQLAlchemy, PyMySQL, Groq SDK, ReportLab, and all other dependencies.

---

## Step 4: Configure MySQL Database

Open MySQL and run:

```sql
-- In MySQL Workbench or MySQL CLI
CREATE DATABASE ai_exam_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## Step 5: Configure Environment Variables

Copy `.env.example` to `.env` and fill in your values:

```bash
copy .env.example .env
```

Edit `.env`:

```env
# Database — change password to your MySQL root password
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/ai_exam_system
DB_PASSWORD=YOUR_PASSWORD

# JWT Secret — generate a random 32+ character string
SECRET_KEY=your-random-secret-key-at-least-32-characters
JWT_SECRET_KEY=your-random-jwt-secret-32-characters-minimum

# Groq API Key — get from https://console.groq.com
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### How to get a Groq API Key:
1. Go to https://console.groq.com
2. Sign up / Log in
3. Navigate to API Keys
4. Create a new key
5. Copy and paste it into `.env`

---

## Step 6: Initialize Database & Create Tables

```bash
python database/setup.py
```

This creates all tables and adds the default admin user.

**Default Admin Login:**
- Email: `admin@examportal.com`
- Password: `Admin@123`

---

## Step 7: Run the Application

```bash
python run.py
```

The server starts at: **http://127.0.0.1:8000**

---

## Step 8: Access the System

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000 | Login page |
| http://127.0.0.1:8000/register | Registration |
| http://127.0.0.1:8000/admin/dashboard | Admin Panel |
| http://127.0.0.1:8000/teacher/dashboard | Teacher Panel |
| http://127.0.0.1:8000/student/dashboard | Student Panel |
| http://127.0.0.1:8000/api/docs | API Documentation (Swagger) |

---

## Step 9: Run Tests

```bash
pip install pytest pytest-asyncio httpx
pytest tests/ -v
```

---

## Project Workflow

### Admin Flow:
1. Login as admin
2. Create Courses (e.g., MCA)
3. Create Subjects (e.g., Data Structures)
4. Create Teacher accounts
5. Create Student accounts

### Teacher Flow:
1. Login as teacher
2. Go to Question Bank → Add manual questions OR use AI Generate
3. Go to Create Exam → Fill details → Save as Draft
4. Go to Exam → Add Questions from Bank
5. Publish Exam
6. Enroll All Students
7. After exam: Evaluate Subjective Answers (AI)
8. View Results & Analytics

### Student Flow:
1. Login as student
2. Go to My Exams → See available exams
3. Click Start Exam
4. Answer questions (auto-saved every 30s)
5. Submit Exam
6. View Results → Generate AI Feedback → Download PDF

---

## Module Quick Reference

| Module | Files |
|--------|-------|
| Auth | app/routers/auth.py, app/services/auth_service.py |
| Admin | app/routers/admin.py, templates/admin/ |
| Teacher | app/routers/teacher.py, templates/teacher/ |
| Student | app/routers/student.py, templates/student/ |
| AI Engine | app/ai_engine/question_generator.py, answer_evaluator.py |
| Database | app/models/, database/schema.sql |
| Security | app/utils/security.py |
| Reports | app/services/report_service.py, app/routers/reports.py |

---

## Viva Preparation Points

1. **Architecture**: FastAPI + SQLAlchemy + MySQL + Jinja2 + REST API
2. **Security**: JWT tokens, bcrypt hashing, CSRF protection, XSS headers
3. **AI Integration**: Groq API with Llama 3.3 70B for question generation and evaluation
4. **Design Patterns**: Service layer pattern, Repository pattern, Dependency Injection
5. **Database**: Normalized schema (3NF), foreign keys, indexes, views
6. **Exam Engine**: Timer, auto-save, tab switch detection, fullscreen enforcement
7. **RBAC**: Three roles (Admin/Teacher/Student) with route-level guards

---

*AI-Enhanced Online Examination System — MCA Final Year Project*
*Technology: Python 3.12 | FastAPI | MySQL 8 | Groq AI (Llama 3.3 70B)*
