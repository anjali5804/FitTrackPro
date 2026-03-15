const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export interface User {
  id: number;
  email: string;
  fullName: string;
  age?: number;
  height?: number;
  weight?: number;
  gender?: string;
  fitnessGoal?: string;
}

export interface Workout {
  id: number;
  userId: number;
  workoutType: string;
  duration: number;
  caloriesBurned: number;
  distance?: number;
  heartRateAvg?: number;
  heartRateMax?: number;
  notes?: string;
  workoutDate: string;
}

export interface Meal {
  id: number;
  userId: number;
  mealType: string;
  foodName: string;
  calories: number;
  protein: number;
  carbs: number;
  fat: number;
  notes?: string;
  mealDate: string;
}

export interface HealthMetrics {
  id: number;
  userId: number;
  weight?: number;
  bmi?: number;
  heartRate?: number;
  bloodPressureSystolic?: number;
  bloodPressureDiastolic?: number;
  steps?: number;
  sleepHours?: number;
  waterIntake?: number;
  mood?: string;
  stressLevel?: number;
  recordedAt: string;
}

export interface DailyStats {
  date: string;
  caloriesBurned: number;
  caloriesConsumed: number;
  workoutMinutes: number;
  sleepHours: number;
  steps: number;
}

export interface DashboardKPIs {
  totalWorkouts: number;
  totalCaloriesBurned: number;
  totalWorkoutMinutes: number;
  averageHeartRate: number;
  currentWeight: number;
  bmi: number;
  totalSteps: number;
  totalSleepHours: number;
  waterIntake: number;
  totalCaloriesConsumed: number;
  totalProtein: number;
  streakDays: number;
  weeklyStats: DailyStats[];
  aiInsights: {
    summary: string;
    recommendations: string[];
    alerts: string[];
  };
}

class ApiClient {
  private baseUrl: string;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
  }

  private async request<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      headers: {
        'Content-Type': 'application/json',
        ...options?.headers,
      },
      ...options,
    });

    if (!response.ok) {
      throw new Error(`API Error: ${response.statusText}`);
    }

    return response.json();
  }

  async register(email: string, password: string, fullName: string) {
    return this.request<any>('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password, full_name: fullName }),
    });
  }

  async registerWithOTP(email: string, password: string, fullName: string) {
    return this.request<any>('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password, full_name: fullName }),
    });
  }

  async sendOTP(email: string) {
    return this.request<any>('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  }

  async verifyOTP(email: string, otp: string) {
    const response = await fetch(`${this.baseUrl}/auth/verify-otp`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, otp }),
    });

    if (!response.ok) {
      throw new Error('OTP verification failed');
    }

    return response.json();
  }

  async resendOTP(email: string) {
    return this.request<any>('/auth/resend-otp', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  }

  async login(email: string, password: string) {
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);
    
    const response = await fetch(`${this.baseUrl}/auth/token`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: formData,
    });

    if (!response.ok) {
      throw new Error('Login failed');
    }

    const data = await response.json();
    localStorage.setItem('token', data.access_token);
    return data;
  }

  logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('userId');
  }

  getToken(): string | null {
    return localStorage.getItem('token');
  }

  async getUser(id: number) {
    return this.request<User>(`/auth/user/${id}`);
  }

  async updateUser(id: number, data: Partial<User>) {
    return this.request<User>(`/auth/user/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  }

  async addWorkout(userId: number, workout: Partial<Workout>) {
    return this.request<Workout>(`/workouts/user/${userId}`, {
      method: 'POST',
      body: JSON.stringify(workout),
    });
  }

  async getWorkouts(userId: number) {
    return this.request<Workout[]>(`/workouts/user/${userId}`);
  }

  async addMeal(userId: number, meal: Partial<Meal>) {
    return this.request<Meal>(`/meals/user/${userId}`, {
      method: 'POST',
      body: JSON.stringify(meal),
    });
  }

  async getMeals(userId: number) {
    return this.request<Meal[]>(`/meals/user/${userId}`);
  }

  async addHealthMetrics(userId: number, metrics: Partial<HealthMetrics>) {
    return this.request<HealthMetrics>(`/health/user/${userId}`, {
      method: 'POST',
      body: JSON.stringify(metrics),
    });
  }

  async getHealthMetrics(userId: number) {
    return this.request<HealthMetrics[]>(`/health/user/${userId}`);
  }

  async getLatestHealthMetrics(userId: number) {
    return this.request<HealthMetrics>(`/health/user/${userId}/latest`);
  }

  async getDashboardKPIs(userId: number) {
    const data = await this.request<any>(`/dashboard/user/${userId}`);
    return {
      totalWorkouts: data.total_workouts,
      totalCaloriesBurned: data.total_calories_burned,
      totalWorkoutMinutes: data.total_workout_minutes,
      averageHeartRate: data.average_heart_rate,
      currentWeight: data.current_weight,
      bmi: data.bmi,
      totalSteps: data.total_steps,
      totalSleepHours: data.total_sleep_hours,
      waterIntake: data.water_intake,
      totalCaloriesConsumed: data.total_calories_consumed,
      totalProtein: data.total_protein,
      streakDays: data.streak_days,
      weeklyStats: data.weekly_stats || [],
      aiInsights: data.ai_insights || { summary: '', recommendations: [], alerts: [] }
    };
  }
}

export const api = new ApiClient(API_BASE_URL);
