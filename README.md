# TaskFlow – Python To-Do List Management System

TaskFlow is a full-stack To-Do List Management System developed using Python Flask, SQLAlchemy, SQLite, HTML, CSS, and JavaScript. It helps users organize daily activities, manage tasks, track progress, and improve productivity through a simple and responsive interface.

## 📌 Project Overview

TaskFlow is designed to make everyday task management easier. Users can create tasks, update task details, set priorities, assign due dates, search tasks, and track completed and pending activities.

The application uses Flask REST APIs for backend communication, SQLAlchemy ORM for database operations, and JavaScript Fetch API for frontend-backend integration.

## 🚀 Key Features

- Create new tasks.
- View all available tasks.
- Update existing task details.
- Delete tasks.
- Mark tasks as completed or pending.
- Set task priorities (High, Medium, Low).
- Assign due dates to tasks.
- Search tasks by keywords.
- Filter tasks based on completion status.
- Dashboard displaying total, pending, and completed tasks.
- Responsive and user-friendly interface.
- REST API integration.
- Input validation and error handling.
- Persistent database storage using SQLAlchemy ORM.
- Automated testing using Pytest.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLAlchemy | Database ORM |
| SQLite | Local database |
| PostgreSQL | Production database (if configured) |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Fetch API | Backend communication |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code hosting |
| Render | Cloud deployment platform |

## 📂 Project Structure

```text
TaskFlow/
├── app.py
├── models.py
├── wsgi.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── app.js
└── tests/
    ├── test_api.py
    └── test_models.py
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

Replace `YOUR-USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR-USERNAME/TaskFlow.git
```

### Step 2: Navigate to the Project Directory

```bash
cd TaskFlow
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\\Scripts\\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open the Application

Open your browser and visit:

http://127.0.0.1:5000
Expected terminal output:
 * Serving Flask app
 * Debug mode: on
 * Running on http://127.0.0.1:5000


Open http://127.0.0.1:5000.
--------------------------------------
If problem occur

* Serving Flask app 'app'
 * Debug mode: on
Address already in use
Port 5000 is in use by another program. Either identify and stop that program, or start the server with a different port.



Port 5000 is already being used by another process. You can stop that process in Ubuntu.

Method 1: Find and kill the process (recommended)
Step 1 – Find which process is using port 5000:

sudo lsof -i :5000

Example output:

COMMAND PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
python  1234 user   3u  IPv4 ...    TCP *:5000 (LISTEN)
Step 2 – Kill the process

Replace 1234 with the actual PID from your output:

sudo kill -9 1234

Step 3 – Run Flask again:

python app.py

Method 2: One command to free port 5000
sudo fuser -k 5000/tcp

Then:

python app.py

Method 3: Use another port (alternative)
In app.py:

if __name__ == "__main__":
    app.run(debug=True, port=5001)

Then run:

python app.py
=-=========================================


The tasks.db SQLite database will be created automatically.
Step 10: Test CRUD operations using Postman

1. Create task
Method: POST

URL: http://127.0.0.1:5000/api/tasks

Select Body → raw → JSON.
{
    "title": "Learn Python",
    "description": "Complete Python CRUD project",
    "priority": "high",
    "due_date": "2026-12-01"
}


Expected status: 201 Created

2. Read tasks
Method: GET
http://127.0.0.1:5000/api/tasks


Example response:
[
    {
        "id": 1,
        "title": "Learn Python",
        "description": "Complete Python CRUD project",
        "priority": "high",
        "completed": false,
        "due_date": "2026-12-01",
        "created_at": "2026-11-27T12:00:00+00:00"
    }
]


3. Update task
Method: PATCH
http://127.0.0.1:5000/api/tasks/1


{
    "title": "Learn Python Flask",
    "priority": "medium"
}


Expected status: 200 OK
4. Complete task
Method: PATCH
http://127.0.0.1:5000/api/tasks/1


{
    "completed": true
}


5. Delete task
Method: DELETE
http://127.0.0.1:5000/api/tasks/1


Expected status: 204 No Content

Keep cookies enabled in Postman and use the same session for all requests. Tasks are isolated by browser or client session.

The TaskFlow application will be available locally.

## 🧪 Testing

TaskFlow supports automated testing using Pytest.

### Install Development Dependencies

```bash
pip install -r requirements-dev.txt
```

### Run Tests

```bash
pytest
```

Tests cover application functionality, API operations, and database model behavior.

## 🔗 REST API Functionality

The backend provides REST API endpoints for managing tasks.

| HTTP Method | Function |
|---|---|
| GET | Retrieve tasks |
| POST | Create a new task |
| PUT / PATCH | Update an existing task |
| DELETE | Delete a task |
| GET | Check application health |

The API uses JSON data for communication between the frontend and backend.

For exact endpoint paths and request formats, refer to `app.py`.

## 📤 Upload Project to GitHub

### Step 1: Initialize Git

```bash
git init
```

### Step 2: Add All Project Files

```bash
git add .
```

### Step 3: Commit the Project

```bash
git commit -m "Initial commit - TaskFlow project"
```

### Step 4: Create a GitHub Repository

1. Visit https://github.com/
2. Sign in to your account.
3. Click **New Repository**.
4. Enter the repository name as `TaskFlow`.
5. Click **Create Repository**.

### Step 5: Connect the Local Repository

Replace `YOUR-USERNAME` with your GitHub username.

```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/TaskFlow.git
```

### Step 6: Push the Code to GitHub

```bash
git push -u origin main
```

Your TaskFlow source code and README will now be available on GitHub.

## ☁️ Cloud Deployment Using Render

TaskFlow can be deployed using Render.

### Step 1: Prepare the Repository

Push your latest project files to GitHub.

### Step 2: Open Render

Visit https://render.com/ and sign in.

### Step 3: Create a Web Service

1. Click **New +**.
2. Select **Web Service**.
3. Connect your GitHub account.
4. Select the TaskFlow repository.

### Step 4: Configure Deployment

**Build Command:**

```bash
pip install -r requirements.txt
```

**Start Command:**

```bash
gunicorn wsgi:app
```

### Step 5: Configure Environment Variables

Configure the production environment variables required by your application, including the database connection URL if using PostgreSQL.

### Step 6: Deploy

Click **Deploy Web Service** and wait for the build and deployment process to complete.

After successful deployment, Render will provide a public application URL.

> **Note:** Configure a persistent production database. SQLite files on temporary cloud storage may not persist across deployments or restarts.

## 🔮 Future Enhancements

- User registration and login authentication.
- Individual user dashboards.
- Email notifications and task reminders.
- Task categories and labels.
- Calendar integration.
- Advanced task analytics.
- Mobile-friendly improvements.

## 🎯 Project Objective

The objective of TaskFlow is to develop a practical task management application while gaining hands-on experience in Python backend development, Flask REST APIs, database integration, frontend-backend communication, CRUD operations, software testing, GitHub version control, and cloud deployment.

## 👨‍💻 Author

**Name:** Your Name

**GitHub:** https://github.com/YOUR-USERNAME

## 📄 License

This project is created for educational and portfolio purposes. You may add an MIT License if you intend to distribute it as an open-source project.

---

**Project Name:** TaskFlow – Python To-Do List Management System

**Technology:** Python, Flask, SQLAlchemy, SQLite, HTML, CSS, JavaScript

**Project Type:** Full-Stack Web Application

**Status:** Developed and prepared for GitHub upload and cloud deployment.
