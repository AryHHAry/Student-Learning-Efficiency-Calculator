# Unit tests for utility functions

import pytest
from utils import (
    calculate_efficiency,
    calculate_burnout_risk,
    calculate_additional_time,
    validate_inputs
)

def test_calculate_efficiency():
    """Test efficiency calculation"""
    efficiency = calculate_efficiency(
        hours=6,
        retention=70,
        difficulty="medium",
        distraction="low",
        method="active_recall"
    )
    assert efficiency > 0
    assert isinstance(efficiency, float)

def test_burnout_risk_high_hours():
    """Test burnout risk with excessive study hours"""
    risk = calculate_burnout_risk(
        hours=10,
        sleep=6,
        distraction="high"
    )
    assert risk > 5  # Should be high risk

def test_burnout_risk_balanced():
    """Test burnout risk with balanced schedule"""
    risk = calculate_burnout_risk(
        hours=6,
        sleep=8,
        distraction="low"
    )
    assert risk < 4  # Should be low risk

def test_additional_time_calculation():
    """Test additional time needed calculation"""
    time = calculate_additional_time(
        current=70,
        target=85,
        difficulty="medium"
    )
    assert time > 0
    assert isinstance(time, float)

def test_validate_inputs_valid():
    """Test input validation with valid data"""
    errors = validate_inputs(
        study_hours=6,
        target_score=85,
        age=17,
        sleep_hours=8
    )
    assert len(errors) == 0

def test_validate_inputs_invalid_hours():
    """Test input validation with invalid study hours"""
    errors = validate_inputs(
        study_hours=20,  # Too high
        target_score=85,
        age=17,
        sleep_hours=8
    )
    assert len(errors) > 0

def test_validate_inputs_invalid_score():
    """Test input validation with invalid target score"""
    errors = validate_inputs(
        study_hours=6,
        target_score=150,  # Too high
        age=17,
        sleep_hours=8
    )
    assert len(errors) > 0

if __name__ == "__main__":
    pytest.main([__file__])