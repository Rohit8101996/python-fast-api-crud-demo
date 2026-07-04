# FastAPIDemo — Production-Ready FastAPI CRUD Project

This repository serves as a **production-ready template** for a FastAPI CRUD application.  
It follows a clean, layered architecture reminiscent of Spring Boot / Enterprise application patterns, making it highly scalable, maintainable, and easy to navigate.

---

## 📂 Project Structure

```text
FastAPIDemo/
├── app/
│   ├── __init__.py
│   ├── main.py              # Controller layer (similar to @RestController)
│   ├── config/              # Configuration package (like @Configuration)
│   │   ├── __init__.py
│   │   ├── db.py            # Database engine & session setup
│   │   └── settings.py      # Environment configurations loader
│   ├── models/              # Entity package (like JPA @Entity)
│   │   └── user.py          # Database User entity
│   ├── schemas/             # DTO (Data Transfer Object) package
│   │   └── user.py          # Pydantic schemas (UserCreate, UserRead)
│   ├── repositories/        # Repository layer (like JpaRepository)
│   │   └── user_repo.py     # Database operations logic
│   ├── services/            # Service layer (like @Service)
│   │   └── user_service.py  # Business logic handler
│   └── utils/               # Utility package
│       └── helpers.py       # Helper functions
├── .env                     # Active environment variables
├── requirements.txt          # Project dependencies (like pom.xml/build.gradle)
└── README.md
```

---

## 🗺️ Architectural Summary Map

| FastAPI Layer / Component | Spring Boot Equivalent | Purpose / Analogy |
|---------------------------|-------------------------|-------------------|
| `app/main.py`             | `@RestController`      | Controller layer: Routing endpoints and handling HTTP requests |
| `app/services/`           | `@Service`             | Service layer: Core business logic processing |
| `app/repositories/`       | `JpaRepository`        | Repository layer: Direct database CRUD operations |
| `app/models/`             | `@Entity`              | Entities: SQLAlchemy database models |
| `app/schemas/`            | DTOs                   | Data Transfer Objects: Input validation and serialization via Pydantic |
| `app/config/`             | `@Configuration`       | Configuration package & application.properties setup |
| `.env`                    | Spring Profiles        | Environment-specific application configurations |

---

## ⚙️ Environment Configuration

Environment variables are stored in a `.env` file located at the project root.

**Example `.env` for SQLite local dev:**
```env
DATABASE_URL=sqlite:///./test.db
```

**For Multiple Environments:**
```env
# .env.dev
DATABASE_URL=sqlite:///./dev.db

# .env.qa
DATABASE_URL=sqlite:///./qa.db

# .env.prod
DATABASE_URL=postgresql://user:pass@prod-host:5432/mydb
```

---

## 📦 Dependencies

List of required packages inside `requirements.txt`:
```text
fastapi
uvicorn
sqlalchemy
pydantic
python-dotenv
```

Install them:
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Project

1. **Activate Virtual Environment**
   ```powershell
   .venv\Scripts\activate
   ```

2. **Run the Server**
   ```bash
   uvicorn app.main:app --reload
   ```

3. **Open Swagger UI**
   👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🏗️ CRUD Endpoints

The project exposes the following standard RESTful API routes:

- `POST /users/` → Create a new user  
- `GET /users/{id}` → Get user by ID  
- `GET /users/` → List all users  
- `DELETE /users/{id}` → Delete user by ID  

---

## 🔄 Switching Environments

To dynamically target and run the application in different environments, swap the active `.env` file before booting the server:

```bash
# Development
cp .env.dev .env
uvicorn app.main:app --reload

# QA
cp .env.qa .env
uvicorn app.main:app --reload

# Production
cp .env.prod .env
uvicorn app.main:app --reload
```

---

## ✅ Summary

- **Clean layered architecture** (Controller → Service → Repository → Model → Config)  
- **Environment separation** via `.env` files (dev/qa/prod)  
- **Auto-documented API** with Swagger UI (`/docs`)  
- **Production-ready packaging** similar to Spring Boot projects  
