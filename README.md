#- FastAPI Basics & HTTP Methods




- What is HTTP?
- What is an API?
- Difference between Client and Server
- REST API Basics
- HTTP Methods:
  - GET
  - POST
  - PUT
  - DELETE
- What are API Endpoints?
- Creating APIs using FastAPI
- Testing APIs using Swagger UI

---

## 🛠️ Technologies Used

- Python 3
- FastAPI
- Uvicorn
- Pydantic

---

## 📁 Project Structure

```
Day-01/
│── main.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the server

```bash
uvicorn main:app --reload
```

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page |
| GET | `/hello` | Returns a welcome message |
| GET | `/about` | Project information |
| POST | `/chat` | Accepts a message and returns a response |

---

## 🧪 Example Request

### POST `/chat`

Request:

```json
{
  "message": "Build Todo App"
}
```

Response:

```json
{
  "plan": [
    "Create frontend",
    "Create backend",
    "Add database",
    "Build CRUD APIs",
    "Deploy project"
  ]
}
```

---

## 🎯 Learning Outcome

By completing this project, I learned how to:

- Build REST APIs using FastAPI
- Create GET and POST endpoints
- Accept JSON request bodies with Pydantic
- Test APIs using Swagger UI
- Structure a simple backend application

---

## 🚀 Next Steps

- Learn React basics
- Connect FastAPI with a frontend
- Build Planner Agent
- Learn LangChain & LangGraph
- Build a Multi-Agent AI Software Engineer

---

⭐ If you found this project useful, feel free to star the repository!