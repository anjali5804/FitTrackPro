# FitTrackPro - Fitness Tracking Application

## Overview
FitTrackPro is a full-stack fitness tracking application designed for college health-related projects. It features a FastAPI backend (Python) and Next.js frontend with shadcn UI, along with AI-powered insights using a local GGUF model.

## Project Status
✅ **Backend**: FastAPI/Python implementation complete and running
✅ **Frontend**: Next.js with shadcn UI structure created
✅ **Database**: SQLAlchemy ORM models created
✅ **AI Integration**: GGUF model (Ministral 3B) integration via Ollama
✅ **Dashboard**: KPI calculations and charting capabilities
✅ **Export**: PDF/PNG/JPG export functionality implemented
✅ **API**: Complete RESTful endpoints with authentication

## Current State

### Backend (Python/FastAPI)
```
FitTrackPro/backend_python/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── core/                # Configuration and security
│   ├── db/                  # Database setup
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── services/            # Business logic
│   └── api/v1/endpoints/    # API route handlers
├── requirements.txt         # Python dependencies
└── .env                     # Environment variables
```

### Frontend (Next.js)
```
FitTrackPro/frontend/
├── src/
│   ├── app/                 # Next.js pages and layout
│   ├── lib/                 # Utilities and API service
│   └── components/          # Reusable components
├── package.json             # npm dependencies
├── tailwind.config.js       # Tailwind CSS configuration
└── tsconfig.json            # TypeScript configuration
```

## Key Features Implemented

### 1. User Management
- Registration with email/password
- JWT-based authentication
- Profile management (name, age, height, weight, goals)
- Password hashing with bcrypt

### 2. Workout Tracking
- Create workouts with type, duration, calories, distance, heart rate
- Retrieve user workouts with filtering
- Delete workouts
- Track various workout types (running, cycling, weightlifting, etc.)

### 3. Meal Tracking
- Log meals with nutritional information (calories, protein, carbs, fat)
- Track meal types (breakfast, lunch, dinner, snack)
- Retrieve and delete meals
- Calculate daily nutrition totals

### 4. Health Metrics
- Track weight, BMI, blood pressure, heart rate
- Monitor steps, sleep hours, water intake
- Record mood and stress levels (1-10 scale)
- Retrieve latest health metrics
- Calculate trends over time

### 5. AI-Powered Insights
- Integration with local Ollama model (Ministral 3B GGUF)
- Generates personalized fitness insights based on user data
- Provides actionable recommendations and health alerts
- Falls back to rule-based insights if AI service unavailable
- Analyzes workout frequency, calorie balance, protein intake

### 6. Dashboard & Analytics
- KPI cards showing key metrics:
  - Total workouts, calories burned, workout time
  - Average heart rate, current weight, BMI
  - Total steps, sleep hours, water intake
  - Calories consumed, protein intake, streak days
- Interactive charts using Recharts:
  - Weekly calories burned vs consumed (bar chart)
  - Weekly workout minutes trend (area chart)
  - Sleep and steps trends (line chart)
  - Calorie balance (pie chart)
- Weekly statistics table
- AI insights panel with summary, recommendations, and alerts

### 7. Export Functionality
- One-click export dashboard as:
  - PNG image
  - JPG image  
  - PDF document
- Uses html2canvas + jsPDF for client-side export
- Preserves styling and layout in exported files

### 8. Technical Features
- Responsive design with Tailwind CSS
- Dark/light mode support
- Type-safe TypeScript implementation
- Comprehensive API documentation (Swagger/OpenAPI at /docs)
- Environment-based configuration
- Proper error handling and validation
- CORS middleware for frontend integration
- Database migrations ready with Alembic structure

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+ 
- Ollama (for AI insights): https://ollama.ai
- Git (optional)

### Backend Setup
```bash
# Navigate to backend
cd FitTrackPro/backend_python

# Install dependencies
pip install -r requirements.txt

# Ensure Ollama is running with your model:
# ollama serve
# ollama run mistral (or ensure Ministral 3B is available)

# Start the server
python -m app.main
# Server runs on http://localhost:8000
# API docs available at http://localhost:8000/docs
```

### Frontend Setup
```bash
# Navigate to frontend
cd FitTrackPro/frontend

# Install dependencies
npm install

# Start development server
npm run dev
# Frontend runs on http://localhost:3000
```

### Environment Variables
Edit `.env` files in both backend and frontend to configure:
- Database connection (SQLite by default, configurable for PostgreSQL/MySQL)
- API URLs
- Ollama model path and base URL
- Secret keys for JWT

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/token` - Login for access token
- `GET /api/v1/auth/user/{id}` - Get user profile

### Workouts
- `POST /api/v1/workouts/user/{userId}` - Add workout
- `GET /api/v1/workouts/user/{userId}` - Get user workouts
- `DELETE /api/v1/workouts/{workoutId}` - Delete workout

### Meals
- `POST /api/v1/meals/user/{userId}` - Add meal
- `GET /api/v1/meals/user/{userId}` - Get user meals
- `DELETE /api/v1/meals/{mealId}` - Delete meal

### Health Metrics
- `POST /api/v1/health/user/{userId}` - Add health metrics
- `GET /api/v1/health/user/{userId}` - Get health metrics
- `GET /api/v1/health/user/{userId}/latest` - Get latest metrics
- `DELETE /api/v1/health/{healthMetricId}` - Delete metric

### Dashboard
- `GET /api/v1/dashboard/user/{userId}` - Get complete dashboard KPIs

## Data Models

### User
- id, email, hashed_password, full_name, age, height, weight, gender, fitness_goal, is_active, timestamps

### Workout
- id, user_id, workout_type, duration, calories_burned, distance, heart_rate_avg, heart_rate_max, notes, workout_date, timestamp

### Meal
- id, user_id, meal_type, food_name, calories, protein, carbs, fat, notes, meal_date, timestamp

### HealthMetrics
- id, user_id, weight, bmi, heart_rate, blood_pressure_systolic, blood_pressure_diastolic, steps, sleep_hours, water_intake, mood, stress_level, recorded_at, timestamp

## Design Decisions

### Backend Choice (Python/FastAPI)
After encountering persistent issues with Java/Spring Boot/Lombok/Maven integration, we selected Python/FastAPI for:
- Faster development and easier debugging
- Excellent automatic API documentation
- Built-in data validation with Pydantic
- High performance with async capabilities
- Rich ecosystem for data science and ML integration
- Simpler deployment and dependency management

### Frontend Choice (Next.js/shadcn UI)
Selected for:
- Excellent developer experience with file-system routing
- Built-in optimization and image handling
- Server-side rendering capabilities
- shadcn UI provides accessible, customizable components
- Tailwind CSS for rapid UI development
- TypeScript support for type safety

### AI Integration Approach
- Uses local Ollama instance to avoid API costs and latency
- Ministral 3B model provides good balance of capability and resource usage
- Fallback mechanism ensures application works even if AI service unavailable
- Prompt engineering focuses on actionable fitness insights
- JSON output parsing for structured data consumption

## Future Enhancements

1. **Database Migration**: Switch to PostgreSQL/MySQL for production use
2. **Social Features**: Add friend connections, challenges, leaderboards
3. **Advanced Analytics**: Machine learning models for prediction and recommendations
4. **Mobile App**: React Native version for iOS/Android
5. **Wearable Integration**: Sync with Fitbit, Apple Watch, Google Fit
6. **Nutrition Database**: Food barcode scanning and meal planning
7. **Exercise Library**: Video demonstrations and proper form guidance
8. **Calendar Integration**: Schedule workouts and view historical data
9. **Export Templates**: Customizable report formats for sharing with trainers/doctors
10. **Gamification**: Badges, achievements, and reward systems

## Troubleshooting

### Common Issues
1. **Port Conflicts**: If ports 8000 or 3000 are in use, change in configuration files
2. **Model Not Found**: Ensure Ollama is running and the model is downloaded
3. **Database Errors**: Check .env file for correct database URL
4. **CORS Issues**: Verify frontend URL is in backend CORS settings
5. **AI Service Unavailable**: Start Ollama service with `ollama serve`

### Logs and Debugging
- Backend: Console output shows startup and request logging
- Frontend: Browser dev tools for debugging
- Database: SQLite file located at ./fittrackpro.db in backend directory

## License
This project is created for educational purposes. Feel free to modify and extend for your specific needs.

## Acknowledgments
- FastAPI team for excellent Python web framework
- Next.js and React teams for frontend innovation
- shadcn UI for beautiful, accessible components
- Ollama team for making local LLM deployment accessible
- Recharts for flexible charting library
- html2canvas and jsPDF for client-side export functionality

--- 

**FitTrackPro v1.0.0** - Ready for your fitness tracking journey!