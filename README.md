# SWYNEX Deployable Backend Service

A JWT-authenticated task management backend built using FastAPI, PostgreSQL, SQLAlchemy and Docker.

## Features

- User registration and login
- Secure password hashing using Argon2
- JWT-based authentication and authorization
- Protected API endpoints
- User-specific task management
- Task CRUD operations
- Request validation using Pydantic
- Interactive API documentation using Swagger UI
- PostgreSQL database integration
- Docker-based application deployment

## Tech Stack

- Python 3.13
- FastAPI
- PostgreSQL 16
- SQLAlchemy
- Pydantic
- JWT
- Argon2
- Docker and Docker Compose

## Project Structure

```text
app/
├── routers/
│   ├── users.py
│   └── tasks.py
├── auth.py
├── config.py
├── database.py
├── dependencies.py
├── main.py
├── models.py
└── schemas.py

Dockerfile
docker-compose.yml
requirements.txt
.env.example
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/komalkowshikkanuri-dotcom/SWYNEX-Deployable-Backend-Service.git
cd SWYNEX-Deployable-Backend-Service
```

### 2. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Set a strong, unique `SECRET_KEY` and configure the database URL.

For local development, the database URL uses port `5433`.

### 3. Start the application

```bash
docker compose up -d --build
```

### 4. Access the API

- API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Get current user |
| POST | `/tasks/` | Create a task |
| GET | `/tasks/` | List user tasks |
| GET | `/tasks/{task_id}` | Retrieve a task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| GET | `/health` | Health check |

## Database

PostgreSQL is used for persistent storage, with SQLAlchemy handling database models and operations.

## Deployment

Docker Compose runs the FastAPI application and PostgreSQL database as separate services.

## Internship

Developed as part of the Backend Developer Internship at SWYNEX Technologies.