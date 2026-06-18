---
name: skillcreator-backend
description: Instructions for backend development, including API design, database architecture, security, and deployment. Use when working on the backend of the Skill-Creator project or similar server-side applications.
---

# Backend Development Skill

This skill outlines the standards, architectures, and best practices for backend development in the Skill-Creator project, focusing on scalability, security, and maintainability.

## When to use this skill

- Use this when designing or implementing RESTful or GraphQL APIs.
- Use this when designing database schemas and managing migrations.
- Use this when implementing authentication, authorization, and security controls.
- Use this when configuring server deployment, CI/CD pipelines, or cloud infrastructure.
- Use this when optimizing server performance and handling concurrency.

## How to use it

### 1. Technology Stack

- **Runtime:** Node.js (LTS) or Python (3.10+).
- **Framework:** 
  - **Node.js:** Express.js (standard), NestJS (enterprise/structured).
  - **Python:** FastAPI (modern/async), Django (batteries-included).
- **Database:** PostgreSQL (Relational), MongoDB (NoSQL), Redis (Caching).
- **ORM/ODM:** Prisma/TypeORM (Node), SQLAlchemy/Tortoise (Python).
- **Containerization:** Docker & Docker Compose.

### 2. Project Structure

Adhere to a clean architecture or layered approach (Controller-Service-Repository):

- `src/controllers/` or `routers/`: Handle incoming HTTP requests and validation.
- `src/services/` or `logic/`: Contain business logic, decoupled from HTTP details.
- `src/repositories/` or `db/`: Handle direct database interactions.
- `src/models/` or `schemas/`: Define data structures and validation schemas (e.g., Pydantic, Zod).
- `src/middlewares/`: Global request processing (Auth, Logging, Error Handling).
- `src/config/`: Environment configuration and secrets management.
- `src/utils/`: Helper functions.

### 3. API Design Guidelines

- **RESTful Principles:** Use proper HTTP methods (GET, POST, PUT, DELETE, PATCH).
- **Resource Naming:** Use plural nouns for resources (e.g., `/users`, `/products`).
- **Versioning:** Always version your API (e.g., `/api/v1/...`).
- **Status Codes:** Return meaningful HTTP status codes:
    - `200 OK` (Success)
    - `201 Created` (Resource created)
    - `400 Bad Request` (Validation error)
    - `401 Unauthorized` (Auth missing/invalid)
    - `403 Forbidden` (Auth valid but insufficient permissions)
    - `404 Not Found` (Resource doesn't exist)
    - `500 Internal Server Error` (Server crash)
- **Pagination:** Implement pagination for all list endpoints (`page`, `limit` or cursor-based).

### 4. Database & Data Management

- **Migrations:** Use migration tools (Prisma Migrate, Alembic) to manage schema changes versioning. Never modify the production DB manually.
- **Indexing:** Add indexes to frequently queried columns (user IDs, timestamps, search fields).
- **Transactions:** Use transactions for operations that modify multiple records to ensure data integrity.
- **Validation:** Validate data at the API boundary (controller) AND at the database level (constraints).

### 5. Security Best Practices

- **Authentication:** Use JWT (Json Web Tokens) or Session-based auth. Prefer standardize libraries (e.g., Passport.js, OAuth2).
- **Authorization:** Implement Role-Based Access Control (RBAC) middleware.
- **Input Sanitization:** Sanitize all inputs to prevent SQL Injection and XSS.
- **Secrets:** Store API keys, DB credentials, and secrets in `.env` files. **NEVER** commit them to Git.
- **Rate Limiting:** Implement rate limiting to prevent abuse/DDoS.
- **Helmet/CORS:** Configure proper CORS headers and security headers (Helmet for Node).

### 6. Testing

- **Unit Tests:** Test individual business logic functions (Services) using Jest/Pytest.
- **Integration Tests:** Test API endpoints with a test database (Supertest/TestClient).
- **Coverage:** Aim for high critical path test coverage.

### 7. Logging & Monitoring

- **Structured Logging:** Use structured loggers (Winston/Pino, Structlog) with log levels (INFO, WARN, ERROR).
- **RequestId:** Tag logs with a unique Request ID to trace requests across services.
- **Error Handling:** Centralized error handling middleware. Avoid leaking stack traces in production.

## Resources

- [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [The Twelve-Factor App](https://12factor.net/)
- [OWASP Top 10 API Security](https://owasp.org/www-project-api-security/)
