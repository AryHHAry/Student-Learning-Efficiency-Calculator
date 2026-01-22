# Input validation and data sanitization

# Student Learning Efficiency Calculator

from typing import Tuple, List, Optional
from config import *

class InputValidator:
    """Validate and sanitize user inputs"""
    
    @staticmethod
    def validate_study_hours(hours: float) -> Tuple[bool, Optional[str]]:
        """Validate study hours input"""
        if not isinstance(hours, (int, float)):
            return False, "Study hours must be a number"
        
        if hours < STUDY_HOURS_MIN:
            return False, f"Study hours cannot be less than {STUDY_HOURS_MIN}"
        
        if hours > STUDY_HOURS_MAX:
            return False, f"Study hours cannot exceed {STUDY_HOURS_MAX}"
        
        return True, None
    
    @staticmethod
    def validate_target_score(score: int) -> Tuple[bool, Optional[str]]:
        """Validate target score input"""
        if not isinstance(score, (int, float)):
            return False, "Target score must be a number"
        
        if score < 1 or score > 100:
            return False, "Target score must be between 1 and 100"
        
        return True, None
    
    @staticmethod
    def validate_age(age: int) -> Tuple[bool, Optional[str]]:
        """Validate age input"""
        if not isinstance(age, int):
            return False, "Age must be a whole number"
        
        if age < AGE_MIN:
            return False, f"Age cannot be less than {AGE_MIN}"
        
        if age > AGE_MAX:
            return False, f"Age cannot exceed {AGE_MAX}"
        
        return True, None
    
    @staticmethod
    def validate_sleep_hours(hours: float) -> Tuple[bool, Optional[str]]:
        """Validate sleep hours input"""
        if not isinstance(hours, (int, float)):
            return False, "Sleep hours must be a number"
        
        if hours < SLEEP_MIN:
            return False, f"Sleep hours cannot be less than {SLEEP_MIN}"
        
        if hours > SLEEP_MAX:
            return False, f"Sleep hours cannot exceed {SLEEP_MAX}"
        
        return True, None
    
    @staticmethod
    def validate_retention_rate(rate: int) -> Tuple[bool, Optional[str]]:
        """Validate retention rate input"""
        if not isinstance(rate, (int, float)):
            return False, "Retention rate must be a number"
        
        if rate < RETENTION_MIN or rate > RETENTION_MAX:
            return False, f"Retention rate must be between {RETENTION_MIN} and {RETENTION_MAX}"
        
        return True, None
    
    @staticmethod
    def validate_difficulty(difficulty: str) -> Tuple[bool, Optional[str]]:
        """Validate difficulty level"""
        valid_levels = list(DIFFICULTY_FACTORS.keys())
        if difficulty not in valid_levels:
            return False, f"Difficulty must be one of: {', '.join(valid_levels)}"
        
        return True, None
    
    @staticmethod
    def validate_distraction_level(level: str) -> Tuple[bool, Optional[str]]:
        """Validate distraction level"""
        valid_levels = list(DISTRACTION_FACTORS.keys())
        if level not in valid_levels:
            return False, f"Distraction level must be one of: {', '.join(valid_levels)}"
        
        return True, None
    
    @staticmethod
    def validate_study_method(method: str) -> Tuple[bool, Optional[str]]:
        """Validate study method"""
        valid_methods = list(STUDY_METHOD_MULTIPLIERS.keys())
        if method not in valid_methods:
            return False, f"Study method must be one of: {', '.join(valid_methods)}"
        
        return True, None
    
    @classmethod
    def validate_all(cls, **kwargs) -> Tuple[bool, List[str]]:
        """Validate all inputs at once"""
        errors = []
        
        if 'study_hours' in kwargs:
            valid, error = cls.validate_study_hours(kwargs['study_hours'])
            if not valid:
                errors.append(error)
        
        if 'target_score' in kwargs:
            valid, error = cls.validate_target_score(kwargs['target_score'])
            if not valid:
                errors.append(error)
        
        if 'age' in kwargs:
            valid, error = cls.validate_age(kwargs['age'])
            if not valid:
                errors.append(error)
        
        if 'sleep_hours' in kwargs:
            valid, error = cls.validate_sleep_hours(kwargs['sleep_hours'])
            if not valid:
                errors.append(error)
        
        if 'retention_rate' in kwargs:
            valid, error = cls.validate_retention_rate(kwargs['retention_rate'])
            if not valid:
                errors.append(error)
        
        if 'difficulty' in kwargs:
            valid, error = cls.validate_difficulty(kwargs['difficulty'])
            if not valid:
                errors.append(error)
        
        if 'distraction_level' in kwargs:
            valid, error = cls.validate_distraction_level(kwargs['distraction_level'])
            if not valid:
                errors.append(error)
        
        if 'study_method' in kwargs:
            valid, error = cls.validate_study_method(kwargs['study_method'])
            if not valid:
                errors.append(error)
        
        return len(errors) == 0, errors