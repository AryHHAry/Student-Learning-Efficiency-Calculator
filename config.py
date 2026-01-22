# Configuration file for Student Learning Efficiency Calculator

# Application settings
APP_NAME = "Student Learning Efficiency Calculator"
APP_VERSION = "1.0.0"
AUTHOR = "Ary HH"
AUTHOR_EMAIL = "aryhharyanto@proton.me"

# Calculation constants based on educational research (2023-2026)
DIFFICULTY_FACTORS = {
    "easy": 0.7,
    "medium": 1.0,
    "hard": 1.4
}

DISTRACTION_FACTORS = {
    "low": 0.8,
    "medium": 1.0,
    "high": 1.3
}

STUDY_METHOD_MULTIPLIERS = {
    "active_recall": 1.2,
    "passive_reading": 0.9,
    "spaced_repetition": 1.15,
    "practice_testing": 1.1
}

# Time conversion factors
ADDITIONAL_TIME_MULTIPLIERS = {
    "easy": 1.5,
    "medium": 2.0,
    "hard": 2.8
}

# Burnout thresholds
BURNOUT_THRESHOLDS = {
    "study_hours_max": 8,
    "sleep_hours_min": 7,
    "high_distraction_penalty": 3,
    "medium_distraction_penalty": 1.5
}

# Performance ranges
PERFORMANCE_RANGES = {
    "excellent": {"min": 90, "max": 100, "salary": "$8,000 - $15,000"},
    "good": {"min": 80, "max": 89, "salary": "$5,000 - $10,000"},
    "average": {"min": 70, "max": 79, "salary": "$2,000 - $6,000"},
    "below_average": {"min": 0, "max": 69, "salary": "$0 - $3,000"}
}

# Benchmark data
BENCHMARKS = {
    "average_student": 3.5,
    "gifted_student": 6.2,
    "optimal_threshold": 5.0
}

# Retention rate defaults
DEFAULT_RETENTION = 70
RETENTION_MIN = 50
RETENTION_MAX = 90

# Study hours constraints
STUDY_HOURS_MIN = 0.5
STUDY_HOURS_MAX = 16.0

# Age constraints
AGE_MIN = 10
AGE_MAX = 25

# Sleep constraints
SLEEP_MIN = 3.0
SLEEP_MAX = 12.0

# API settings (for future use)
API_VERSION = "v1"
API_RATE_LIMIT = 100  # requests per hour
API_TIMEOUT = 30  # seconds

# Visualization settings
CHART_COLORS = {
    "primary": "#1f77b4",
    "success": "#2ecc71",
    "warning": "#f39c12",
    "danger": "#e74c3c",
    "info": "#3498db",
    "secondary": "#95a5a6"
}

# Progress projection days
PROJECTION_DAYS = 30