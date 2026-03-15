import requests
import json
from typing import List, Dict, Any
from app.core.config import settings

def generate_insights(
    user_id: int,
    total_workouts: int,
    total_calories_burned: int,
    total_calories_consumed: int,
    total_protein: float
) -> Dict[str, Any]:
    """
    Generate AI insights using Ollama with local GGUF model
    Falls back to rule-based insights if Ollama is unavailable
    """
    try:
        prompt = f"""You are a fitness expert AI assistant. Analyze this user's weekly fitness data and provide personalized insights.

User's Weekly Fitness Data:
- Total Workouts: {total_workouts}
- Calories Burned: {total_calories_burned}
- Calories Consumed: {total_calories_consumed}
- Protein Intake: {total_protein} grams

Provide your response in JSON format with these exact keys:
{{
    "summary": "A brief 2-3 sentence summary of their fitness progress",
    "recommendations": ["Recommendation 1", "Recommendation 2", "Recommendation 3"],
    "alerts": ["Alert 1"] (empty array if no alerts)
}}

Only respond with valid JSON, no other text."""

        response = requests.post(
            f"{settings.OLLAMA_BASE_URL}/api/generate",
            json={
                "model": settings.OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "max_tokens": 500
                }
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            response_text = result.get("response", "")
            
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            
            if start_idx != -1 and end_idx != 0:
                json_str = response_text[start_idx:end_idx]
                insights = json.loads(json_str)
                
                return {
                    "summary": insights.get("summary", ""),
                    "recommendations": insights.get("recommendations", []),
                    "alerts": insights.get("alerts", [])
                }
        
        raise Exception("Failed to get AI response")
        
    except Exception as e:
        print(f"AI insights error: {e}")
        return get_fallback_insights(total_workouts, total_calories_burned, 
                                   total_calories_consumed, total_protein)

def get_fallback_insights(
    total_workouts: int,
    total_calories_burned: int,
    total_calories_consumed: int,
    total_protein: float
) -> Dict[str, Any]:
    """
    Generate fallback insights using rules when AI is unavailable
    """
    recommendations = []
    alerts = []
    
    if total_workouts < 3:
        recommendations.append("Try to increase workout frequency to at least 3 times per week")
    else:
        recommendations.append("Great job maintaining a consistent workout routine!")
    
    if total_calories_consumed > total_calories_burned + 500:
        recommendations.append("Consider adjusting your diet to create a calorie deficit for weight loss")
        alerts.append("High calorie intake detected - monitor portion sizes")
    elif total_calories_burned > total_calories_consumed + 500:
        recommendations.append("You may need to increase calorie intake to support your activity level")
    
    if total_protein < 50:
        recommendations.append("Increase protein intake to support muscle recovery (aim for 50g+)")
        alerts.append("Low protein intake - consider adding more protein-rich foods")
    
    if not recommendations:
        recommendations.append("Keep up the excellent work on your fitness journey!")
        recommendations.append("Maintain your current nutrition and exercise balance")
    
    summary = f"You've completed {total_workouts} workouts this week, burning {total_calories_burned} calories. "
    summary += f"Your nutrition shows {total_calories_consumed} calories consumed with {total_protein}g of protein. "
    
    if total_workouts >= 3:
        summary += "Your workout consistency is commendable!"
    else:
        summary += "Consider increasing your workout frequency for better results."
    
    return {
        "summary": summary,
        "recommendations": recommendations,
        "alerts": alerts
    }
