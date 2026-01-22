import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Page config
st.set_page_config(
    page_title="Student Learning Efficiency Calculator",
    page_icon="📚",
    layout="wide"
)

# Language data
LANGUAGES = {
    "English": {
        "title": "Student Learning Efficiency Calculator",
        "vision": "Vision",
        "vision_text": "This tool aims to increase awareness and decision-making for efficient education, helping students optimize study time for optimal results.",
        "warning": "⚠️ This is a rough estimation tool, not a substitute for teacher consultation or professional academic guidance.",
        "main_inputs": "Main Inputs",
        "study_hours": "Daily Study Hours",
        "subject": "Subject/Topic",
        "difficulty": "Difficulty Level",
        "target_score": "Target Score (1-100)",
        "optional_inputs": "Optional Personal Factors",
        "age": "Age",
        "sleep_hours": "Sleep Hours per Day",
        "study_method": "Study Method",
        "retention": "Retention Rate (%)",
        "distraction": "Distraction Level",
        "calculate": "Calculate Efficiency",
        "results": "Results",
        "efficiency": "Learning Efficiency",
        "additional_time": "Additional Time Needed",
        "burnout_risk": "Burnout Risk Score",
        "productivity": "Daily Productivity",
        "financial_impact": "Potential Financial Impact",
        "what_if": "What-If Scenario Simulation",
        "adjust_hours": "Adjust Study Hours",
        "performance_change": "Performance Change",
        "visualization": "Visualizations",
        "progress_chart": "Learning Progress Over Time",
        "time_distribution": "Time Distribution",
        "benchmark": "Benchmark Comparison",
        "recommendations": "Optimization Recommendations",
        "footer": "Created by Ary HH (aryhharyanto@proton.me) – For student learning efficiency calculation",
        "active_recall": "Active Recall",
        "passive_reading": "Passive Reading",
        "spaced_repetition": "Spaced Repetition",
        "practice_testing": "Practice Testing",
        "low": "Low",
        "medium": "Medium",
        "high": "High",
        "easy": "Easy",
        "hard": "Hard",
        "hours": "hours",
        "days": "days",
        "current_performance": "Current Performance Estimate",
        "salary_boost": "Potential Salary Boost (Annual)",
        "study": "Study",
        "rest": "Rest",
        "distracted": "Distracted",
        "you": "You",
        "average": "Average Student",
        "gifted": "Gifted Student",
        "target_reached": "Target Already Reached!",
        "no_additional_time": "No additional time needed"
    },
    "Indonesia": {
        "title": "Kalkulator Efisiensi Belajar Siswa",
        "vision": "Visi",
        "vision_text": "Tool ini bertujuan meningkatkan kesadaran dan pengambilan keputusan untuk pendidikan efisien, membantu siswa mengoptimalkan waktu belajar untuk hasil optimal.",
        "warning": "⚠️ Ini adalah alat estimasi kasar, bukan pengganti konsultasi guru atau bimbingan akademik profesional.",
        "main_inputs": "Input Utama",
        "study_hours": "Jam Belajar Harian",
        "subject": "Subjek/Topik",
        "difficulty": "Tingkat Kesulitan",
        "target_score": "Target Nilai (1-100)",
        "optional_inputs": "Faktor Pribadi Opsional",
        "age": "Umur",
        "sleep_hours": "Jam Tidur per Hari",
        "study_method": "Metode Belajar",
        "retention": "Tingkat Retensi (%)",
        "distraction": "Tingkat Distraksi",
        "calculate": "Hitung Efisiensi",
        "results": "Hasil",
        "efficiency": "Efisiensi Belajar",
        "additional_time": "Waktu Tambahan Diperlukan",
        "burnout_risk": "Skor Risiko Burnout",
        "productivity": "Produktivitas Harian",
        "financial_impact": "Dampak Finansial Potensial",
        "what_if": "Simulasi Skenario What-If",
        "adjust_hours": "Sesuaikan Jam Belajar",
        "performance_change": "Perubahan Performa",
        "visualization": "Visualisasi",
        "progress_chart": "Progres Belajar Seiring Waktu",
        "time_distribution": "Distribusi Waktu",
        "benchmark": "Perbandingan Benchmark",
        "recommendations": "Rekomendasi Optimasi",
        "footer": "Dibuat oleh Ary HH (aryhharyanto@proton.me) – Untuk perhitungan efisiensi belajar siswa",
        "active_recall": "Active Recall",
        "passive_reading": "Passive Reading",
        "spaced_repetition": "Spaced Repetition",
        "practice_testing": "Practice Testing",
        "low": "Rendah",
        "medium": "Sedang",
        "high": "Tinggi",
        "easy": "Mudah",
        "hard": "Sulit",
        "hours": "jam",
        "days": "hari",
        "current_performance": "Estimasi Performa Saat Ini",
        "salary_boost": "Potensi Kenaikan Gaji (Tahunan)",
        "study": "Belajar",
        "rest": "Istirahat",
        "distracted": "Terdistraksi",
        "you": "Anda",
        "average": "Siswa Rata-rata",
        "gifted": "Siswa Berbakat",
        "target_reached": "Target Sudah Tercapai!",
        "no_additional_time": "Tidak perlu waktu tambahan"
    }
}

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = "English"

# Language selector
lang = st.sidebar.selectbox("Language / Bahasa", ["English", "Indonesia"], key="lang_select")
st.session_state.language = lang
t = LANGUAGES[lang]

# Title and vision
st.title(t["title"])

with st.expander(t["vision"]):
    st.info(t["vision_text"])

st.warning(t["warning"])

# Main inputs
st.header(t["main_inputs"])
col1, col2, col3, col4 = st.columns(4)

with col1:
    study_hours = st.number_input(t["study_hours"], min_value=0.5, max_value=16.0, value=4.0, step=0.5)

with col2:
    subject = st.selectbox(t["subject"], ["Math", "Science", "Language", "History", "Arts", "Other"])

with col3:
    difficulty_map = {t["easy"]: "easy", t["medium"]: "medium", t["hard"]: "hard"}
    difficulty_display = st.selectbox(t["difficulty"], list(difficulty_map.keys()), index=1)
    difficulty = difficulty_map[difficulty_display]

with col4:
    target_score = st.number_input(t["target_score"], min_value=1, max_value=100, value=85)

# Optional inputs
st.header(t["optional_inputs"])
col5, col6, col7, col8, col9 = st.columns(5)

with col5:
    age = st.number_input(t["age"], min_value=10, max_value=25, value=16)

with col6:
    sleep_hours = st.number_input(t["sleep_hours"], min_value=3.0, max_value=12.0, value=7.5, step=0.5)

with col7:
    method_map = {
        t["active_recall"]: "active_recall",
        t["passive_reading"]: "passive_reading",
        t["spaced_repetition"]: "spaced_repetition",
        t["practice_testing"]: "practice_testing"
    }
    method_display = st.selectbox(t["study_method"], list(method_map.keys()))
    study_method = method_map[method_display]

with col8:
    retention_rate = st.slider(t["retention"], min_value=50, max_value=90, value=70)

with col9:
    distraction_map = {t["low"]: "low", t["medium"]: "medium", t["high"]: "high"}
    distraction_display = st.selectbox(t["distraction"], list(distraction_map.keys()), index=0)
    distraction_level = distraction_map[distraction_display]

# Calculation functions
def calculate_efficiency(hours, retention, difficulty, distraction, method):
    difficulty_factor = {"easy": 0.7, "medium": 1.0, "hard": 1.4}[difficulty]
    distraction_factor = {"low": 0.8, "medium": 1.0, "high": 1.3}[distraction]
    method_bonus = {"active_recall": 1.2, "passive_reading": 0.9, "spaced_repetition": 1.15, "practice_testing": 1.1}[method]
    
    retention_decimal = retention / 100
    efficiency = (hours * retention_decimal * method_bonus) / (difficulty_factor * distraction_factor)
    return round(efficiency, 2)

def calculate_current_performance(efficiency, base=50):
    performance = base + (efficiency * 8)
    return min(100, max(0, round(performance, 1)))

def calculate_additional_time(current, target, difficulty):
    gap = max(0, target - current)
    if gap == 0:
        return 0
    difficulty_multiplier = {"easy": 1.5, "medium": 2.0, "hard": 2.8}[difficulty]
    additional_hours = gap * difficulty_multiplier / 10
    return round(additional_hours, 1)

def calculate_burnout_risk(hours, sleep, distraction):
    risk = 0
    if hours > 8:
        risk += (hours - 8) * 1.5
    if sleep < 7:
        risk += (7 - sleep) * 2
    if distraction == "high":
        risk += 3
    elif distraction == "medium":
        risk += 1.5
    return min(10, max(0, round(risk, 1)))

def get_burnout_explanation(risk):
    if risk < 3:
        return "Low risk - Healthy balance maintained"
    elif risk < 5:
        return "Moderate risk - Monitor study-life balance"
    elif risk < 7:
        return "Elevated risk - Consider reducing hours or improving sleep"
    else:
        return "High risk - Action needed! Reduce study load and prioritize rest"

def calculate_productivity(efficiency, hours):
    max_productivity = 100
    if hours == 0:
        return 0
    productivity = (efficiency / hours) * 20
    return min(max_productivity, max(0, round(productivity, 1)))

def estimate_financial_impact(performance):
    if performance >= 90:
        return "$8,000 - $15,000"
    elif performance >= 80:
        return "$5,000 - $10,000"
    elif performance >= 70:
        return "$2,000 - $6,000"
    else:
        return "$0 - $3,000"

def generate_recommendations(efficiency, burnout, hours, sleep, distraction):
    recs = []
    if burnout > 7:
        recs.append("🚨 Critical: Reduce study hours immediately and increase sleep to at least 7-8 hours")
    elif burnout > 5:
        recs.append("⚠️ Warning: Consider taking regular breaks every 90 minutes")
    
    if sleep < 7:
        recs.append("💤 Increase sleep to 7-9 hours for better retention and cognitive function")
    
    if distraction == "high":
        recs.append("📵 Eliminate distractions: Use apps like Forest, turn off notifications")
    
    if efficiency < 3:
        recs.append("📚 Switch to active learning methods (practice testing, active recall)")
    
    if hours > 10:
        recs.append("⏰ Quality over quantity: 6-8 focused hours often beat 10+ distracted hours")
    elif hours < 3:
        recs.append("⏰ Consider increasing study time to 4-6 hours for better results")
    
    if not recs:
        recs.append("✅ Current approach looks balanced - maintain consistency!")
    
    return recs

# Calculate button
if st.button(t["calculate"], type="primary"):
    # Core calculations
    efficiency = calculate_efficiency(study_hours, retention_rate, difficulty, distraction_level, study_method)
    current_performance = calculate_current_performance(efficiency)
    additional_time = calculate_additional_time(current_performance, target_score, difficulty)
    burnout_risk = calculate_burnout_risk(study_hours, sleep_hours, distraction_level)
    productivity = calculate_productivity(efficiency, study_hours)
    financial_impact = estimate_financial_impact(current_performance)
    
    # Results
    st.header(t["results"])
    
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    with metric_col1:
        st.metric(t["efficiency"], f"{efficiency}", help="Higher is better")
        st.metric(t["current_performance"], f"{current_performance}/100")
    
    with metric_col2:
        if additional_time > 0:
            days_needed = round(additional_time / study_hours, 1) if study_hours > 0 else 0
            st.metric(t["additional_time"], f"{additional_time} {t['hours']}", 
                     help=f"≈ {days_needed} {t['days']}")
        else:
            st.metric(t["additional_time"], t["no_additional_time"])
            st.success(t["target_reached"])
    
    with metric_col3:
        risk_color = "🟢" if burnout_risk < 3 else "🟡" if burnout_risk < 7 else "🔴"
        st.metric(t["burnout_risk"], f"{risk_color} {burnout_risk}/10")
        st.caption(get_burnout_explanation(burnout_risk))
    
    with metric_col4:
        st.metric(t["productivity"], f"{productivity}%")
        st.metric(t["salary_boost"], financial_impact)
    
    # What-If Simulation
    st.header(t["what_if"])
    sim_hours = st.slider(t["adjust_hours"], min_value=0.5, max_value=16.0, value=study_hours, step=0.5, key="sim")
    
    sim_efficiency = calculate_efficiency(sim_hours, retention_rate, difficulty, distraction_level, study_method)
    sim_performance = calculate_current_performance(sim_efficiency)
    delta = sim_performance - current_performance
    
    st.metric(t["performance_change"], f"{sim_performance}/100", delta=f"{delta:+.1f}")
    
    # Visualizations
    st.header(t["visualization"])
    
    viz_col1, viz_col2 = st.columns(2)
    
    with viz_col1:
        st.subheader(t["progress_chart"])
        days = 30
        progress_data = []
        
        # Fix: Handle case when additional_time is 0 or study_hours is 0
        if additional_time > 0 and study_hours > 0:
            days_to_target = additional_time / study_hours
            for day in range(days):
                if days_to_target > 0:
                    daily_perf = current_performance + (day * (target_score - current_performance) / days_to_target)
                else:
                    daily_perf = current_performance
                progress_data.append(min(target_score, daily_perf))
        else:
            # Target already reached or no study time
            progress_data = [current_performance] * days
        
        fig1, ax1 = plt.subplots(figsize=(8, 4))
        ax1.plot(range(days), progress_data, marker='o', linewidth=2, markersize=4, color='#1f77b4')
        ax1.axhline(y=target_score, color='r', linestyle='--', label=f'Target: {target_score}')
        ax1.set_xlabel('Days')
        ax1.set_ylabel('Performance Score')
        ax1.set_title('Projected Learning Progress')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        st.pyplot(fig1)
    
    with viz_col2:
        st.subheader(t["time_distribution"])
        rest_time = max(0, 24 - study_hours - sleep_hours)
        distraction_time = {"low": 0.5, "medium": 1.5, "high": 3}[distraction_level]
        effective_study = max(0, study_hours - distraction_time)
        
        labels = [t["study"], t["rest"], t["distracted"]]
        sizes = [effective_study, rest_time, min(distraction_time, study_hours)]
        colors = ['#2ecc71', '#3498db', '#e74c3c']
        
        fig2, ax2 = plt.subplots(figsize=(6, 6))
        ax2.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors)
        ax2.set_title('Daily Time Distribution')
        st.pyplot(fig2)
    
    # Benchmark comparison
    st.subheader(t["benchmark"])
    benchmark_data = {
        t["you"]: efficiency,
        t["average"]: 3.5,
        t["gifted"]: 6.2
    }
    
    fig3, ax3 = plt.subplots(figsize=(8, 4))
    bars = ax3.bar(benchmark_data.keys(), benchmark_data.values(), color=['#e74c3c', '#95a5a6', '#f39c12'])
    ax3.set_ylabel('Efficiency Score')
    ax3.set_title('Efficiency Benchmark Comparison')
    ax3.axhline(y=5, color='g', linestyle='--', alpha=0.5, label='Optimal threshold')
    ax3.legend()
    
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}', ha='center', va='bottom')
    
    st.pyplot(fig3)
    
    # Recommendations
    st.header(t["recommendations"])
    recommendations = generate_recommendations(efficiency, burnout_risk, study_hours, sleep_hours, distraction_level)
    
    for rec in recommendations:
        st.write(f"• {rec}")
    
    # API Hook placeholder (for future integration)
    with st.expander("API Integration (Future)"):
        st.code(f"""
# Future API endpoint structure
POST /api/v1/calculate
{{
    "study_hours": {study_hours},
    "subject": "{subject}",
    "difficulty": "{difficulty}",
    "target_score": {target_score},
    "retention_rate": {retention_rate},
    "distraction": "{distraction_level}"
}}

Response:
{{
    "efficiency": {efficiency},
    "current_performance": {current_performance},
    "burnout_risk": {burnout_risk},
    "recommendations": {recommendations[:2]}
}}
        """, language="json")

# Footer
st.markdown("---")
st.caption(t["footer"])

# Analytics logging placeholder (anonymized)
st.sidebar.markdown("---")
st.sidebar.caption("📊 Anonymous usage logged for educational insights")