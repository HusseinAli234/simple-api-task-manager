# 📝 Task Manager API

A simple and fast REST API for managing a task list, built with **FastAPI** and **Pydantic**. Data is stored in-memory, making this project an excellent starting point for learning API design principles, data validation, and query filtering.

## 🚀 Tech Stack

* **Python** 3.10+
* **FastAPI** (API Web Framework)
* **Pydantic v2** (Data Validation)
* **Uvicorn** (ASGI Server for running the application)

---

## 🛠️ Installation and Setup

1. **Clone the repository or create the project files:**
Ensure you have two files in the same directory: `db.py` (containing the data models) and `main.py` (containing the core application logic).
2. **Install the required dependencies:**
```bash
pip install fastapi uvicorn

```


3. **Start the local development server:**
```bash
uvicorn main:app --reload

```


4. **Open the interactive API documentation:**
Once the server is running, navigate to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser to access the interactive Swagger UI.

---

## 📋 API Specification and Examples

### 1. Create a Task

* **Method:** `POST`
* **Path:** `/tasks`
* **Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Pick up milk, eggs, and bread from the local store"
}

```


* **Sample Success Response (`200 OK`):**
```json
{
  "id": 0,
  "title": "Buy groceries",
  "description": "Pick up milk, eggs, and bread from the local store",
  "status": "todo",
  "created_at": "2026-06-11T13:45:00.123456"
}

```



---

### 2. Get All Tasks (with Filtering)

* **Method:** `GET`
* **Path:** `/tasks`
* **Query Parameters:** `status` (optional). Allowed values: `todo`, `in_progress`, `done`.
* **Sample Request with Filter:** `/tasks?status=todo`
* **Sample Success Response (`200 OK`):**
```json
[
  {
    "id": 0,
    "title": "Buy groceries",
    "description": "Pick up milk, eggs, and bread from the local store",
    "status": "todo",
    "created_at": "2026-06-11T13:45:00.123456"
  }
]

```



---

### 3. Get a Specific Task by ID

* **Method:** `GET`
* **Path:** `/tasks/{id}`
* **Sample Success Response for `/tasks/0` (`200 OK`):**
```json
{
  "id": 0,
  "title": "Buy groceries",
  "description": "Pick up milk, eggs, and bread from the local store",
  "status": "todo",
  "created_at": "2026-06-11T13:45:00.123456"
}

```


* **Sample Error Response if Task Not Found (`404 Not Found`):**
```json
{
  "detail": "Task not found"
}

```



---

### 4. Update Task Status

* **Method:** `PUT`
* **Path:** `/tasks/{id}`
* **Request Body:**
```json
{
  "status": "in_progress"
}

```


* **Sample Success Response (`200 OK`):**
```json
{
  "id": 0,
  "title": "Buy groceries",
  "description": "Pick up milk, eggs, and bread from the local store",
  "status": "in_progress",
  "created_at": "2026-06-11T13:45:00.123456"
}

```



---

### 5. Delete a Task

* **Method:** `DELETE`
* **Path:** `/tasks/{id}`
* **Sample Success Response (`200 OK`):**
```json
{
  "message": "Task deleted"
}

```



---

## 📂 Project Structure

```text
├── db.py      # Enums and Pydantic models (Data Schemas)
├── main.py    # FastAPI initialization, In-Memory DB (dict), and endpoints
└── README.md  # Project documentation

```
