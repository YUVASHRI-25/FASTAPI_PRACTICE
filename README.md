# FastAPI Bookstore & Student Management API

A FastAPI-based REST API for managing books and students. The project includes two main applications: a Book Management API with PostgreSQL database integration and a Student Management API with in-memory storage.

## Project Overview

This project demonstrates FastAPI best practices including:
- RESTful API design with CRUD operations
- Pydantic models for data validation
- SQLAlchemy ORM for database interactions
- Dependency injection with FastAPI's `Depends`
- Error handling with HTTP exceptions
- Path parameters and optional query parameters

## Features

### 📚 Book Management API (`dbmain.py`)
- **GET** `/books/` - Retrieve all books
- **GET** `/books/{book_id}` - Retrieve a specific book by ID
- **POST** `/books/` - Create a new book
- **PUT** `/books/{book_id}` - Update an existing book
- **DELETE** `/books/{book_id}` - Delete a book

### 👨‍🎓 Student Management API (`myapi.py`)
- **GET** `/` - Health check endpoint
- **GET** `/get-student/{student_id}` - Retrieve a student by ID (validation: 0 < ID < 3)
- **GET** `/get-by-name/{student_id}` - Search student by name
- **POST** `/create-student/{student_id}` - Create a new student
- **PUT** `/update-student/{student_id}` - Update student information
- **DELETE** `/delete-student/{student_id}` - Delete a student

## Project Structure

```
fastapi/
├── main.py              # Pydantic model examples and tests
├── myapi.py             # Student Management FastAPI app
├── dbmain.py            # Book Management FastAPI app
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic schemas for validation
├── service.py           # Business logic and database operations
├── db.py                # Database configuration and setup
└── README.md            # This file
```

## Data Models

### Book
```json
{
  "id": 1,
  "title": "string",
  "author": "string",
  "description": "string",
  "year": 2024
}
```

### Student
```json
{
  "name": "string",
  "age": 20,
  "year": "Year 12"
}
```

## Prerequisites

- Python 3.9+
- PostgreSQL
- pip

## Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd fastapi
```

### 2. Create a virtual environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
```

### 4. Database Setup

Update the database connection string in `db.py`:
```python
SQLALCHEMY_DATABASE_URL = "postgresql://username:password@localhost/bookstore"
```

Replace:
- `username` - Your PostgreSQL username (default: postgres)
- `password` - Your PostgreSQL password
- `localhost` - Your database host
- `bookstore` - Your database name

Create the database tables:
```python
from db import create_database
create_database()
```

## Running the Applications

### Book Management API
```bash
uvicorn dbmain:app --reload --port 8000
```

### Student Management API
```bash
uvicorn myapi:app --reload --port 8001
```

### Run Both on Different Ports
```bash
# Terminal 1
uvicorn dbmain:app --reload --port 8000

# Terminal 2
uvicorn myapi:app --reload --port 8001
```

## API Documentation

Once running, access interactive API documentation:
- **Swagger UI**: `http://localhost:8000/docs` (or 8001 for student API)
- **ReDoc**: `http://localhost:8000/redoc` (or 8001 for student API)

## Example Requests

### Create a Book
```bash
curl -X POST "http://localhost:8000/books/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "description": "A classic American novel",
    "year": 1925
  }'
```

### Get All Books
```bash
curl "http://localhost:8000/books/"
```

### Create a Student
```bash
curl -X POST "http://localhost:8001/create-student/1" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice",
    "age": 20,
    "year": "year 12"
  }'
```

### Get a Student
```bash
curl "http://localhost:8001/get-student/1"
```

## Key Components

### `db.py`
- PostgreSQL connection setup using SQLAlchemy
- Session management with dependency injection
- Database table creation utility

### `models.py`
- `Book` - SQLAlchemy ORM model for books table

### `schemas.py`
- `BookBase` - Base book schema with common fields
- `BookCreate` - Schema for creating new books
- `BookUpdate` - Schema for updating books (all fields optional)
- `Book` - Full book schema with ID for responses

### `service.py`
- CRUD operations for books:
  - `create_book()` - Add new book to database
  - `get_book()` - Retrieve all books
  - `get_book_by_id()` - Retrieve specific book
  - `update_book()` - Update book details
  - `delete_book()` - Remove book from database

### `myapi.py`
- In-memory student management
- Full CRUD operations
- Path parameter validation
- Optional query parameters

## Error Handling

The API returns appropriate HTTP status codes:
- `200 OK` - Successful request
- `201 Created` - Resource created successfully
- `400 Bad Request` - Invalid input data
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework |
| `uvicorn` | ASGI server |
| `sqlalchemy` | ORM and database toolkit |
| `psycopg2-binary` | PostgreSQL adapter |
| `pydantic` | Data validation |

## Notes

- The Student API uses in-memory storage, so data is lost when the server restarts
- The Book API persists data in PostgreSQL
- Path parameters support validation (e.g., student_id must be between 0 and 3)
- Optional fields in update schemas allow partial updates

## Future Improvements

- Add authentication and authorization
- Implement pagination for list endpoints
- Add logging
- Write unit tests
- Add request/response examples in schemas
- Implement caching
- Add API rate limiting

## License

[Add your license here]

## Contact

[Add your contact information here]
