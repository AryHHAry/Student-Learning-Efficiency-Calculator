Utility functions for Student Learning Efficiency Calculator

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from config import *

def calculate_efficiency(hours, retention, difficulty, distraction, method):
    """
    Calculate learning efficiency score
    
    Formula: (study_hours × retention_rate × method_bonus) / (difficulty_factor × distraction_factor)
    Based on educational research 2023-2026
    """
    difficulty_factor = DIFFICULTY_FACTORS[difficulty]
    distraction_factor = DISTRACTION_FACTORS[distraction]
    method_bonus = STUDY_METHOD_MULTIPLIERS[method]
    
    retention_decimal = retention / 100
    efficiency = (hours * retention_decimal * method_bonus) / (difficulty_factor * distraction_factor)
    return round(efficiency, 2)

def calculate_current_performance(efficiency, base=50):
    """
    Estimate current performance based on efficiency score
    
    Higher efficiency = higher performance
    Capped at 100, minimum 0
    """
    performance = base + (efficiency * 8)
    return min(100, max(0, round(performance, 1)))

def calculate_additional_time(current, target, difficulty):
    """
    Calculate additional study hours needed to reach target score
    
    Factors in difficulty level and performance gap
    """
    gap = max(0, target - current)
    if gap == 0:
        return 0.0
    difficulty_multiplier = ADDITIONAL_TIME_MULTIPLIERS[difficulty]
    additional_hours = gap * difficulty_multiplier / 10
    return round(additional_hours, 1)

def calculate_burnout_risk(hours, sleep, distraction):
    """
    Calculate burnout risk score (0-10)
    
    Risk factors:
    - Study hours > 8/day
    - Sleep < 7 hours
    - High distraction levels
    """
    risk = 0
    
    # Excessive study hours penalty
    if hours > BURNOUT_THRESHOLDS["study_hours_max"]:
        risk += (hours - BURNOUT_THRESHOLDS["study_hours_max"]) * 1.5
    
    # Insufficient sleep penalty
    if sleep < BURNOUT_THRESHOLDS["sleep_hours_min"]:
        risk += (BURNOUT_THRESHOLDS["sleep_hours_min"] - sleep) * 2
    
    # Distraction penalty
    if distraction == "high":
        risk += BURNOUT_THRESHOLDS["high_distraction_penalty"]
    elif distraction == "medium":
        risk += BURNOUT_THRESHOLDS["medium_distraction_penalty"]
    
    return min(10, max(0, round(risk, 1)))

def get_burnout_explanation(risk):
    """Get human-readable burnout risk explanation"""
    if risk < 3:
        return "Low risk - Healthy balance maintained"
    elif risk < 5:
        return "Moderate risk - Monitor study-life balance"
    elif risk < 7:
        return "Elevated risk - Consider reducing hours or improving sleep"
    else:
        return "High risk - Action needed! Reduce study load and prioritize rest"

def calculate_productivity(efficiency, hours):
    """Calculate daily productivity percentage"""
    if hours == 0:
        return 0
    max_productivity = 100
    productivity = (efficiency / hours) * 20
    return min(max_productivity, max(0, round(productivity, 1)))

def estimate_financial_impact(performance):
    """Estimate potential annual salary boost based on academic performance"""
    for category, data in PERFORMANCE_RANGES.items():
        if data["min"] <= performance <= data["max"]:
            return data["salary"]
    return "$0 - $3,000"

def generate_recommendations(efficiency, burnout, hours, sleep, distraction, method):
    """Generate personalized optimization recommendations"""
    recs = []
    
    # Critical burnout warnings
    if burnout > 7:
        recs.append("🚨 Critical: Reduce study hours immediately and increase sleep to at least 7-8 hours")
    elif burnout > 5:
        recs.append("⚠️ Warning: Consider taking regular breaks every 90 minutes (Pomodoro technique)")
    
    # Sleep optimization
    if sleep < 7:
        recs.append("💤 Increase sleep to 7-9 hours for better retention and cognitive function")
    elif sleep > 9:
        recs.append("💤 Excessive sleep may indicate poor sleep quality - consider sleep hygiene")
    
    # Distraction management
    if distraction == "high":
        recs.append("📵 Eliminate distractions: Use apps like Forest, turn off notifications, study in quiet environment")
    elif distraction == "medium":
        recs.append("📵 Reduce distractions: Set specific study blocks with phone in airplane mode")
    
    # Efficiency optimization
    if efficiency < 3:
        recs.append("📚 Switch to active learning methods (practice testing, active recall) instead of passive reading")
    elif efficiency > 6:
        recs.append("✨ Excellent efficiency! Maintain current study habits and consider peer tutoring")
    
    # Study hours optimization
    if hours > 10:
        recs.append("⏰ Quality over quantity: 6-8 focused hours often beat 10+ distracted hours")
    elif hours < 3:
        recs.append("⏰ Consider increasing study time to 4-6 hours for better results")
    
    # Method-specific recommendations
    if method == "passive_reading":
        recs.append("📖 Upgrade to active recall or practice testing for 20-30% better retention")
    
    # Balanced approach praise
    if not recs or (efficiency > 4 and burnout < 4 and 6 <= hours <= 8):
        recs.append("✅ Current approach looks balanced - maintain consistency!")
    
    return recs

def generate_progress_projection(current_performance, target_score, additional_time, study_hours, days=30):
    """Generate projected learning progress over time"""
    progress_data = []
    
    # Handle edge cases
    if additional_time == 0 or study_hours == 0:
        # Target already reached or no study time
        return [current_performance] * days
    
    days_to_target = additional_time / study_hours
    
    if days_to_target > 0:
        daily_increment = (target_score - current_performance) / days_to_target
    else:
        daily_increment = 0
    
    for day in range(days):
        daily_perf = current_performance + (day * daily_increment)
        progress_data.append(min(target_score, max(current_performance, daily_perf)))
    
    return progress_data

def calculate_time_distribution(study_hours, sleep_hours, distraction_level):
    """Calculate daily time distribution"""
    distraction_time_map = {"low": 0.5, "medium": 1.5, "high": 3.0}
    distraction_time = distraction_time_map[distraction_level]
    
    effective_study = max(0, study_hours - distraction_time)
    rest_time = max(0, 24 - study_hours - sleep_hours)
    
    return {
        "effective_study": effective_study,
        "rest": rest_time,
        "distracted": min(distraction_time, study_hours),
        "sleep": sleep_hours
    }

def validate_inputs(study_hours, target_score, age, sleep_hours):
    """Validate user inputs"""
    errors = []
    
    if study_hours < STUDY_HOURS_MIN or study_hours > STUDY_HOURS_MAX:
        errors.append(f"Study hours must be between {STUDY_HOURS_MIN} and {STUDY_HOURS_MAX}")
    
    if target_score < 1 or target_score > 100:
        errors.append("Target score must be between 1 and 100")
    
    if age < AGE_MIN or age > AGE_MAX:
        errors.append(f"Age must be between {AGE_MIN} and {AGE_MAX}")
    
    if sleep_hours < SLEEP_MIN or sleep_hours > SLEEP_MAX:
        errors.append(f"Sleep hours must be between {SLEEP_MIN} and {SLEEP_MAX}")
    
    return errors

def get_study_schedule_recommendation(efficiency, hours, burnout):
    """Generate optimal study schedule"""
    if burnout > 6:
        return {
            "sessions": 2,
            "duration": 2,
            "breaks": 30,
            "note": "Reduce load - focus on recovery"
        }
    elif efficiency < 3:
        return {
            "sessions": 4,
            "duration": 1.5,
            "breaks": 15,
            "note": "Short focused sessions with active recall"
        }
    else:
        return {
            "sessions": 3,
            "duration": 2,
            "breaks": 20,
            "note": "Balanced approach - maintain consistency"
        }

def calculate_subject_difficulty_adjustment(subject):
    """Adjust difficulty based on subject type"""
    subject_multipliers = {
        "Math": 1.2,
        "Science": 1.15,
        "Language": 1.0,
        "History": 0.95,
        "Arts": 0.9,
        "Other": 1.0
    }
    return subject_multipliers.get(subject, 1.0)

def export_results_to_dict(results):
    """Export calculation results to dictionary for API/logging"""
    return {
        "timestamp": datetime.now().isoformat(),
        "efficiency": results["efficiency"],
        "current_performance": results["current_performance"],
        "additional_time": results["additional_time"],
        "burnout_risk": results["burnout_risk"],
        "productivity": results["productivity"],
        "financial_impact": results["financial_impact"],
        "recommendations": results["recommendations"]
    }

def calculate_weekly_summary(daily_efficiency, target_hours=40):
    """Calculate weekly study summary"""
    avg_efficiency = np.mean(daily_efficiency) if daily_efficiency else 0
    total_effective_hours = sum(daily_efficiency)
    
    return {
        "average_efficiency": round(avg_efficiency, 2),
        "total_effective_hours": round(total_effective_hours, 2),
        "target_completion": round((total_effective_hours / target_hours) * 100, 1) if target_hours > 0 else 0
    }