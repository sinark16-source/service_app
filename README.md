# Service Marketplace App

A service marketplace application built with FastAPI, React, and PostgreSQL.

## Project Structure

- `backend/` – Python FastAPI application.
- `frontend/` – React application powered by Vite.
- `database/` – SQL database schema.

## Technologies

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- React
- Vite
- JavaScript

## Installation

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Configure your database connection using an environment variable:

```bash
export DATABASE_URL="your_database_connection"
```

Start the backend:

```bash
uvicorn main:app --reload
```

API documentation: `http://localhost:8000/docs`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

## Development Status

This project is under active development.

Some features, including authentication, security, database migrations, and production deployment, require further development.

## License

Not specified yet.
