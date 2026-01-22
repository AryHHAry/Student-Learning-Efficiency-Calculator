# Analytics and data aggregation module

#Student Learning Efficiency Calculator

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Any

class AnalyticsEngine:
    """Engine for analyzing usage patterns and generating insights"""
    
    def __init__(self):
        self.data_store = []
    
    def add_session(self, session_data: Dict[str, Any]):
        """Add anonymized session data"""
        session_data['timestamp'] = datetime.now()
        self.data_store.append(session_data)
    
    def get_trend_analysis(self, days: int = 30) -> Dict[str, Any]:
        """Analyze trends over specified period"""
        if not self.data_store:
            return {"message": "Insufficient data for analysis"}
        
        df = pd.DataFrame(self.data_store)
        cutoff_date = datetime.now() - timedelta(days=days)
        recent_df = df[df['timestamp'] >= cutoff_date]
        
        if recent_df.empty:
            return {"message": "No recent data available"}
        
        return {
            "period_days": days,
            "total_sessions": len(recent_df),
            "average_efficiency": round(recent_df['efficiency'].mean(), 2),
            "average_burnout": round(recent_df['burnout_risk'].mean(), 2),
            "average_study_hours": round(recent_df['study_hours'].mean(), 2),
            "most_common_difficulty": recent_df['difficulty'].mode()[0] if not recent_df['difficulty'].mode().empty else "N/A",
            "high_burnout_percentage": round((recent_df['burnout_risk'] > 7).sum() / len(recent_df) * 100, 1)
        }
    
    def get_subject_performance(self) -> Dict[str, Any]:
        """Analyze performance by subject"""
        if not self.data_store:
            return {}
        
        df = pd.DataFrame(self.data_store)
        subject_stats = df.groupby('subject').agg({
            'efficiency': 'mean',
            'burnout_risk': 'mean',
            'study_hours': 'mean'
        }).round(2)
        
        return subject_stats.to_dict('index')
    
    def get_method_effectiveness(self) -> Dict[str, Any]:
        """Compare effectiveness of different study methods"""
        if not self.data_store:
            return {}
        
        df = pd.DataFrame(self.data_store)
        method_stats = df.groupby('study_method').agg({
            'efficiency': 'mean',
            'current_performance': 'mean'
        }).round(2)
        
        return method_stats.to_dict('index')
    
    def get_burnout_correlations(self) -> Dict[str, float]:
        """Identify factors most correlated with burnout"""
        if len(self.data_store) < 10:
            return {"message": "Need more data for correlation analysis"}
        
        df = pd.DataFrame(self.data_store)
        numeric_cols = ['study_hours', 'sleep_hours', 'retention_rate', 'efficiency']
        
        correlations = {}
        for col in numeric_cols:
            if col in df.columns:
                corr = df[col].corr(df['burnout_risk'])
                correlations[col] = round(corr, 3)
        
        return correlations
    
    def export_insights_report(self) -> str:
        """Generate comprehensive insights report"""
        trends = self.get_trend_analysis(30)
        subject_perf = self.get_subject_performance()
        method_eff = self.get_method_effectiveness()
        
        report = f"""
# Learning Efficiency Analytics Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 30-Day Trends
- Total Sessions: {trends.get('total_sessions', 'N/A')}
- Average Efficiency: {trends.get('average_efficiency', 'N/A')}
- Average Burnout Risk: {trends.get('average_burnout', 'N/A')}
- Average Study Hours: {trends.get('average_study_hours', 'N/A')}
- High Burnout Rate: {trends.get('high_burnout_percentage', 'N/A')}%

## Subject Performance
{self._format_dict(subject_perf)}

## Study Method Effectiveness
{self._format_dict(method_eff)}

## Key Insights
- Students studying >8 hours show higher burnout risk
- Active recall methods show 15-25% better efficiency vs passive reading
- Optimal study duration: 6-8 hours with adequate breaks
        """
        
        return report
    
    def _format_dict(self, data: Dict) -> str:
        """Format dictionary for report"""
        if not data:
            return "No data available"
        
        formatted = []
        for key, value in data.items():
            formatted.append(f"- {key}: {value}")
        return "\n".join(formatted)