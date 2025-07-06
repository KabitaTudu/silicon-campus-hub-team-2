# 🎓 Silicon Campus Hub

Welcome to the documentation of **Silicon Campus Hub**, a modular and secure API backend designed using **FastAPI**. This system handles campus services such as user authentication, announcements, and a robust lost & found feature.

---

## ❓ What is an API?

An **API (Application Programming Interface)** is a set of defined rules and protocols that allow software applications to communicate and exchange data securely and efficiently.

---

## ⚡ Why FastAPI?

**FastAPI** is a modern, high-performance web framework for building APIs with Python 3.6+ using type hints. It is asynchronous, auto-generates documentation (Swagger), and is easy to use.

---

## 📚 About Our Project

The **Silicon Campus Hub** is a FastAPI-based platform built to streamline academic services and digitalize student-admin interactions through secure and structured APIs.

---

## 🌟 Core Features:

### 👥 User Management  
Secure login/register system with role-based access (e.g., Student, Admin)

### 📢 Announcements Module  
Admins can post notices; students can view all relevant updates in real-time.

### 🧳 Lost & Found System  
Students can report lost items or search for found ones posted by others.

---

## 🔧 Tech Stack

| Layer           | Technology                        |
|-----------------|------------------------------------|
| 💻 **Language**  | Python 3.9+                        |
| 🚀 **Framework** | FastAPI                            |
| 🔐 **Auth**      | JWT (JSON Web Tokens)              |
| 🗃️ **Database**   | SQLite (can be upgraded to PostgreSQL/MySQL) |
| 🔗 **ORM**       | SQLAlchemy                         |
| 📦 **Validation**| Pydantic for request/response models |
| 🧪 **Testing/UI**| Swagger UI (auto-generated `/docs`) |
| ⚙️ **Server**     | Uvicorn (ASGI server)              |
| 📁 **Structure** | Modular routers, schemas, and models |

---

## 🗂️ Project Structure

```
silicon-campus-hub/
│
├── app/
│   ├── core/                       # Core configuration files
│   │   ├── __init__.py
│   │   ├── config.py               # Configuration (e.g., SECRET_KEY, DB URL)
│   │   ├── db.py                   # Database engine and session
│   │   └── security.py             # JWT, token handling, role management
│   │
│   ├── services/                   # API route handlers
│   |    ├── __init__.py
|   |    ├── announcement.py        
|   |    ├── lost_found.py
|   |    └── users.py
│   │
│   ├── main.py                     # App entry point and router registration
│   ├── models.py                   # SQLAlchemy models
│   └── schema.py                   # Pydantic schemas
│
├── .gitignore                      # Git ignore file
├── LICENSE                         # License information
├── README.md                       # Main project documentation
├── Silicon_Campus_Hub.md           # Team-style documentation or project draft
├── requirements.txt                # Python dependencies

```

---

## 🧪 API Endpoints Overview

### 👤 User Authentication
| Method | Endpoint    | Access | Description              |
|--------|-------------|--------|--------------------------|
| POST   | `/login`    | Public | User login (JWT token)   |
| POST   | `/logout`   | Auth   | Logout with token        |

### 📢 Announcements
| Method | Endpoint               | Access | Description                  |
|--------|------------------------|--------|------------------------------|
| GET    | `/announcements`       | Public | View all announcements       |
| POST   | `/announcements`       | Admin  | Create a new announcement    |

### 🎒 Lost & Found
| Method | Endpoint                         | Access      | Description                      |
|--------|----------------------------------|-------------|----------------------------------|
| GET    | `/lost-found`                    | Public      | View all entries                 |
| GET    | `/lost-found/{id}`               | Public      | View entry by ID                 |
| POST   | `/lost-found`                    | Auth        | Post new lost/found entry        |
| DELETE | `/admin/lost-found/{id}/delete`  | Admin Only  | Delete entry by ID (admin only)  |

---

## 🛠️ Project Setup

### 📦 Prerequisites

- Python 3.9+
- Git
- (Optional) Virtualenv or Conda

---

### 🧾 Installation Steps

```bash
# 1. Clone the repository
git clone https://github.com/Syllogistek-System/silicon-campus-hub-team-2/
cd silicon-campus-hub-team-2

# 2. Create virtual environment
python -m venv venv
macos/linux: venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn app.main:app --reload
```

---

## 🗄️ Database Configuration

- **Default**: SQLite (file-based DB)
- DB connection is handled in `app/core/db.py`
- You can switch to **PostgreSQL** or **MySQL** by updating the DB URL in `engine = create_engine(...)`

---

### 🔗 Swagger UI

After running the server, open:
```
http://127.0.0.1:8000/docs
```

Here you can:
- Test all endpoints
- See schema validation
- Use your JWT token for protected routes

---

## 👨‍💻 Team Members

| Name                   | Silicon ID   | Email                              |
|------------------------|--------------|-------------------------------------|
| Jiban Sangram Biswal   | 24BCSH21     | cse.24bcsh21@silicon.ac.in          |
| Karan Prakash Samal    | 24BCSA84     | cse.24bcsa84@silicon.ac.in          |
| Kabita Tudu            | 24BCSJ21     | cse.24bcsj21@silicon.ac.in          |
| Priya Singh            | 24BEEC89     | eee.24beec89@silicon.ac.in          |
| Priyanshu Priyadarshi  | 24BEEB19     | eee.24beeb19@silicon.ac.in          |

---

## 🎯 Roles & Responsibilities

| Team Member               | Responsibilities                                                                 |
|---------------------------|----------------------------------------------------------------------------------|
| **Jiban Sangram Biswal**  | User authentication, JWT tokens, password validation                            |
| **Karan Prakash Samal**   | Announcement feature: endpoints, models, and schemas                            |
| **Kabita Tudu**           | Full Lost & Found module: CRUD endpoints, Swagger schema, router setup          |
| **Priya Singh**           | Documentation authoring, testing support, API validation using Swagger          |
| **Priyanshu Priyadarshi** | End-to-end testing, Swagger UI usage, JWT token auth flow, run verification     |

---

## ✅ Conclusion

The **Silicon Campus Hub** showcases how modern API design with FastAPI can transform academic service platforms. With secure authentication, modular structure, and real-time documentation, this system can be scaled across any institution.

---

> Built with 🐍 Python + 💡 FastAPI by students of **Silicon Institute of Technology**  
> GitHub Repository: [https://github.com/Syllogistek-System/silicon-campus-hub-team-2/](https://github.com/Syllogistek-System/silicon-campus-hub-team-2/)
