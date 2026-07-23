# FastAPI Auth Kit

A lightweight FastAPI authentication starter kit for building secure APIs with user registration, login, token-based authentication, and protected endpoints.

## Overview

🚀 This project is a FastAPI authentication starter kit for building secure APIs with user registration, login, logout, token-based authentication, protected endpoints and Redis-backed session or cache support.

It provides a clean foundation for developers who want to add account-based access control to their backend with minimal boilerplate. The starter is designed to be easy to understand, easy to extend and suitable for building production-style authentication flows while keeping the implementation simple and maintainable.

## Features

- ⚙️ FastAPI application structure with modular organization
- 👤 User registration and login flow
- 🔐 JWT-based authentication for stateless API access
- ♻️ Refresh token support with secure token issuance and validation
- 🔄 Refresh token rotation for improved session security and revocation workflows
- 🚪 Logout endpoint for revoking the current session
- 🔒 logout_all_sessions endpoint for revoking all active sessions for a user
- 🔑 Password hashing for secure credential storage
- 🛡️ Protected route support via dependency injection
- 🧪 Pydantic models for request validation
- 🗄️ Redis integration for token/session caching or shared auth state
- 📦 Easy extension for custom auth requirements and business-specific policies
- 🚦 Clean foundations for secure backend service development

## Tech Stack

- 🐍 Python
- ⚡ FastAPI
- 🧩 Pydantic
- 🪪 JWT / token-based authentication
- 🗄️ SQLAlchemy
- 🔴 Redis for caching, session support, or token-related workflows

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/your-org/fastapi_auth_kit.git
   cd fastapi_auth_kit
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies with uv:

   ```bash
   uv sync
   ```

## Configuration

Set the required environment variables before running the app, for example:

```env
URL = "postgresql+psycopg://<username>:<password>@<host>/<database>"
JWT_KEY = "JWT_SECRET_KEY"
ALGORITHM = "JWT_ALGORITHM"
REDIS_HOST = 'localhost'
REDIS_PORT = 6379
GMAIL_APP_PASSWORD ="eeeebbbbnnnngggg"
```

## Running the App

Start the development server:

```bash
uvicorn app.main:app --reload
```

Then open:

- http://127.0.0.1:8000/docs for Swagger UI
- http://127.0.0.1:8000/redoc for ReDoc

## Basic Usage

Typical flow:

1. Register a new user
2. Sign in with valid credentials
3. Receive a JWT access token
4. Include the token in the Authorization header
5. Access protected routes

Example:

```http
Authorization: Bearer <your-access-token>
```

