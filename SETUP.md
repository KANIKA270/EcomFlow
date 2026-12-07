
# EcomFlow - Development Setup Guide

## 1. Project Overview

EcomFlow is an AI-first business communication and workflow
automation platform.

Tagline: Every Conversation Moves Business Forward.

## 2. Technology Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic Settings

## 3. Restore Project in Google Colab

Clone the repository:

    !git clone https://github.com/KANIKA270/EcomFlow.git /content/EcomFlow

## 4. Install Backend Dependencies

    !pip install -r /content/EcomFlow/backend/requirements.txt

## 5. Configure Environment Variables

Set DATABASE_URL securely using environment variables.
Never commit passwords, API keys or .env files to GitHub.

## 6. Start the Backend

Add the backend directory to Python's import path:

    import sys
    sys.path.insert(0, "/content/EcomFlow/backend")

Start the FastAPI application using Uvicorn:

    !uvicorn app.main:app --app-dir /content/EcomFlow/backend --host 0.0.0.0 --port 8000

## 7. API Documentation

FastAPI documentation:

    /docs

Health endpoint:

    /health

## 8. GitHub Repository

https://github.com/KANIKA270/EcomFlow

## 9. Development Rule

Save every completed development milestone to GitHub.

Google Colab is a temporary development environment.
GitHub is the permanent source repository.

Do not commit credentials or confidential business data.
