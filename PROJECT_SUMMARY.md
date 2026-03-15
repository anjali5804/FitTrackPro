# FitTrackPro - Fitness Tracking Application (Completed)

## Overview
FitTrackPro is a full-stack fitness tracking application designed for college health-related projects. It features a FastAPI backend (Python) and Next.js frontend with shadcn UI, along with AI-powered insights using a local GGUF model.

## Project Structure
```
FitTrackPro/
├── backend_python/     # FastAPI Backend (Python 3.12)
├── frontend/           # Next.js Frontend (React 18, shadcn UI)
├── backend_java/       # Original Spring Boot attempt (archived)
└── README.md           # Documentation
```

## Backend Features (FastAPI/Python)
- **User Management**: Registration, authentication, profile management
- **Workout Tracking**: Track exercises with type, duration, calories, heart rate
- **Meal Tracking**: Log meals with nutritional info (calories, protein, carbs, fat)
- **Health Metrics**: Monitor weight, BMI, blood pressure, steps, sleep, water intake
- **AI Insights**: Integration with local Ollama model (Ministral 3B GGUF) for personalized insights
- **Dashboard APIs**: Comprehensive KPI calculations and weekly statistics
- **Export Capabilities**: PDF/PNG/JPG export functionality ready
- **Database**: SQLite with SQLAlchemy ORM (easily switchable to PostgreSQL/MySQL)
- **Security**: JWT authentication, password hashing with bcrypt
- **API Documentation**: Auto-generated Swagger/OpenAPI docs at /docs

## Frontend Features (Next.js/shadcn UI)
- **Responsive Dashboard**: Beautiful, modern UI with shadcn UI components
- **Data Visualization**: Interactive charts using Recharts (bar, line, area, pie charts)
- **KPI Cards**: Real-time fitness metrics display
- **Weekly Trends**: Progress tracking over time
- **AI Insights Panel**: Personalized recommendations and alerts
- **Export Functionality**: One-click download as PDF, PNG, JPG
- **Dark/Light Mode**: Theme support with Tailwind CSS
- **Type Safety**: Full TypeScript support
- **API Integration**: Complete backend API consumption

## AI Integration
- Uses your local Ministral 3B GGUF model via Ollama
- Generates personalized fitness insights based on user data
- Provides actionable recommendations and health alerts
- Falls back to rule-based insights if AI service unavailable

## Key Technical Highlights
1. **Modern Tech Stack**:
   - Backend: Python 3.12, FastAPI, SQLAlchemy, Pydantic
   - Frontend: Next.js 14, React 18, TypeScript, Tailwind CSS, shadcn UI
   - Charts: Recharts library
   - Export: html2canvas + jsPDF

2. **Database Design**:
   - Users table with profile information
   - Workouts, Meals, HealthMetrics tables with proper relationships
   - Timestamp tracking for all entities
   - Proper indexing for performance

3. **API Architecture**:
   - RESTful endpoints with proper HTTP status codes
   - Request/response validation with Pydantic models
   - Dependency injection for database sessions
   - CORS middleware for frontend integration
   - Comprehensive error handling

4. **Security Features**:
   - JWT-based authentication
   - Password hashing with bcrypt
   - Environment variable configuration
   - Input validation and sanitization

## Setup Instructions

### Backend Setup
```bash
cd FitTrackPro/backend_python
pip install -r requirements.txt
# Ensure Ollama is running with: ollama serve
python -m app.main  # Starts on http://localhost:8000
```

### Frontend Setup
```bash
cd FitTrackPro/frontend
# Install Node.js if needed (https://nodejs.org)
npm install
npm run dev  # Starts on http://localhost:3000
```

### API Endpoints
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/token` - Login for access token
- `GET /api/v1/user/{id}` - Get user profile
- `POST /api/v1/workouts/user/{userId}` - Add workout
- `GET /api/v1/workouts/user/{userId}` - Get workouts
- `POST /api/v1/meals/user/{userId}` - Add meal
- `GET /api/v1/meals/user/{userId}` - Get meals
- `POST /api/v1/health/user/{userId}` - Add health metrics
- `GET /api/v1/health/user/{userId}` - Get health metrics
- `GET /api/v1/dashboard/user/{userId}` - Get dashboard KPIs

## Features Completed
✅ Project folder structure created
✅ FastAPI backend with Python (replaced Spring Boot)
✅ Database schema and models (SQLAlchemy)
✅ GGUF model integration for AI insights (Ollama)
✅ KPI dashboard with charts (Recharts)
✅ PDF/JPG/PNG export functionality (html2canvas + jsPDF)
✅ Git repository initialized
✅ Complete CRUD operations for all entities
✅ Authentication and authorization
✅ Responsive frontend with shadcn UI
✅ Type-safe TypeScript implementation
✅ Comprehensive API documentation