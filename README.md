# FastAPI Blog API

Modern REST API for a blog built with FastAPI featuring complete authentication and CRUD operations.

## 🚀 Technologies

- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **PostgreSQL** - Relational database
- **Alembic** - Database migrations
- **JWT** - Authentication and authorization
- **Pydantic** - Data validation
- **Pytest** - Testing framework

## 📋 Features

- ✅ User registration and authentication
- ✅ CRUD operations for blog posts
- ✅ Pagination and search functionality
- ✅ Search by title and content
- ✅ Automatic API documentation (Swagger/OpenAPI)
- ✅ Data validation
- ✅ Error handling

## 🛠️ Installation and Setup

1. **Clone the repository:**
```bash
git clone <repository-url>
cd fastapi-blog-api
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables:**
```bash
cp env.example .env
# Edit .env file
```

5. **Run migrations:**
```bash
alembic upgrade head
```

6. **Start the server:**
```bash
uvicorn app.main:app --reload
```

## 📚 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login
- `POST /auth/refresh` - Refresh token

### Posts
- `GET /posts` - Get all posts (with pagination)
- `GET /posts/{post_id}` - Get specific post
- `POST /posts` - Create new post
- `PUT /posts/{post_id}` - Update post
- `DELETE /posts/{post_id}` - Delete post

## 🧪 Testing

```bash
pytest
```

## 📖 API Documentation

After starting the server, documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🏗️ Architecture

```
app/
├── main.py              # Application entry point
├── config.py            # Configuration
├── database.py          # Database setup
├── models/              # SQLAlchemy models
├── schemas/             # Pydantic schemas
├── api/                 # API routes
├── core/                # Core functionality
└── tests/               # Tests
```

## 📸 Screenshots

- Automatic API documentation
- Interactive endpoint testing
- Real-time data validation
