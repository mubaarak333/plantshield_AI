import os
from groq import Groq
from dotenv import load_dotenv
import json

load_dotenv()

class LLMService:
    def __init__(self):
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            print("Warning: GROQ_API_KEY not set. LLM features will be limited.")
            self.client = None
        else:
            self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"
    
    def explain_forecast(self, forecast_data, weather_data, plant_info):
        """Explain forecast results in natural language"""
        if not self.client:
            return self._fallback_explanation(forecast_data, weather_data, plant_info)
        
        prompt = f"""You are an expert energy analyst for renewable power plants. Analyze this forecast data and provide clear insights.

Plant Information:
- Type: {plant_info['type']}
- Capacity: {plant_info['capacity_mw']} MW
- Location: {plant_info['location']}

Tomorrow's Forecast Summary:
- Peak Generation: {max(forecast_data['predictions'])} MW at {forecast_data['peak_hour']}:00
- Average Generation: {sum(forecast_data['predictions'])/len(forecast_data['predictions']):.2f} MW
- Total Energy: {sum(forecast_data['predictions'])/4:.2f} MWh

Weather Conditions:
- Temperature Range: {weather_data['temp_min']}°C to {weather_data['temp_max']}°C
- Cloud Cover: {weather_data['avg_cloud_cover']}%
- Wind Speed: {weather_data['avg_wind_speed']} m/s

Provide a brief analysis covering:
1. Expected performance and key generation periods
2. Weather impact on generation
3. Any risks or concerns
4. Recommendations for operators

Keep response under 150 words, professional tone."""

        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.7,
                max_tokens=300
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM Error: {e}")
            return self._fallback_explanation(forecast_data, weather_data, plant_info)
    
    def explain_risk(self, schedule_data, simulation_results, plant_info):
        """Explain scheduling risks and recommendations"""
        if not self.client:
            return self._fallback_risk_explanation(schedule_data, simulation_results)
        
        prompt = f"""You are an energy market risk analyst. Analyze this scheduling decision and explain the risks.

Plant: {plant_info['type']} - {plant_info['capacity_mw']} MW

Scheduling Summary:
- Total Scheduled Energy: {schedule_data['total_scheduled_energy']:.2f} MWh
- Expected Penalty: ₹{simulation_results['expected_penalty']:,.0f}
- Risk Probability: {simulation_results['risk_probability']*100:.1f}%

High Risk Periods:
{self._format_high_risk_periods(schedule_data['risk_analysis'])}

Weather Risks:
- Cloud Cover Variability: {schedule_data.get('cloud_risk', 'Moderate')}
- Wind Speed Uncertainty: {schedule_data.get('wind_risk', 'Moderate')}

Provide:
1. Risk assessment (Low/Medium/High)
2. Main risk factors
3. Recommended actions
4. Monitoring priorities

Keep under 150 words, actionable advice."""

        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.7,
                max_tokens=300
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM Error: {e}")
            return self._fallback_risk_explanation(schedule_data, simulation_results)
    
    def answer_question(self, question, context_data):
        """Answer user questions about their plant operations"""
        if not self.client:
            return "LLM service not available. Please configure GROQ_API_KEY."
        
        prompt = f"""You are an AI assistant for GridMind AI renewable energy platform. Answer the user's question based on their plant data.

Context:
{json.dumps(context_data, indent=2)}

User Question: {question}

Provide a clear, concise answer based on the data. If the question cannot be answered with available data, explain what information would be needed."""

        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.7,
                max_tokens=400
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM Error: {e}")
            return "I'm having trouble processing your question right now. Please try again."
    
    def generate_daily_report(self, forecast_data, schedule_data, plant_info):
        """Generate comprehensive daily report"""
        if not self.client:
            return self._fallback_daily_report(forecast_data, schedule_data, plant_info)
        
        prompt = f"""Generate a professional daily operations report for a {plant_info['type']} power plant.

Plant: {plant_info['name']} ({plant_info['capacity_mw']} MW)
Date: {schedule_data['date']}

Key Metrics:
- Forecasted Generation: {forecast_data['total_energy']:.2f} MWh
- Scheduled Generation: {schedule_data['total_scheduled_energy']:.2f} MWh
- Expected Revenue: ₹{schedule_data.get('expected_revenue', 0):,.0f}
- Risk Level: {schedule_data['risk_level']}
- Expected Penalty: ₹{schedule_data['expected_penalty']:,.0f}

Create a structured report with:
1. Executive Summary
2. Generation Forecast
3. Risk Assessment
4. Operational Recommendations
5. Grid Compliance Status

Professional format, under 250 words."""

        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.7,
                max_tokens=500
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM Error: {e}")
            return self._fallback_daily_report(forecast_data, schedule_data, plant_info)
    
    def _format_high_risk_periods(self, risk_analysis):
        """Format high risk periods for prompt"""
        high_risk = [r for r in risk_analysis if r['risk_probability'] > 0.15]
        if not high_risk:
            return "No high-risk periods identified"
        
        periods = []
        for r in high_risk[:3]:  # Top 3
            hour = r['time_block'] // 4
            periods.append(f"  - {hour:02d}:00 - Risk: {r['risk_probability']*100:.0f}%, Penalty: ₹{r['expected_penalty']:,.0f}")
        
        return "\n".join(periods)
    
    def _fallback_explanation(self, forecast_data, weather_data, plant_info):
        """Fallback explanation when LLM unavailable"""
        peak_gen = max(forecast_data['predictions'])
        avg_gen = sum(forecast_data['predictions'])/len(forecast_data['predictions'])
        
        return f"""Forecast Analysis for {plant_info['type'].title()} Plant:

Peak generation expected at {forecast_data['peak_hour']}:00 with {peak_gen:.1f} MW. Average generation: {avg_gen:.1f} MW.

Weather conditions show {weather_data['avg_cloud_cover']}% cloud cover and temperatures ranging {weather_data['temp_min']}°C to {weather_data['temp_max']}°C.

Recommendation: Monitor weather updates closely and prepare for potential variations during peak hours."""
    
    def _fallback_risk_explanation(self, schedule_data, simulation_results):
        """Fallback risk explanation"""
        risk_level = "High" if simulation_results['risk_probability'] > 0.2 else "Medium" if simulation_results['risk_probability'] > 0.1 else "Low"
        
        return f"""Risk Assessment: {risk_level}

Expected penalty: ₹{simulation_results['expected_penalty']:,.0f}
Risk probability: {simulation_results['risk_probability']*100:.1f}%

The schedule has been optimized to balance generation commitments with deviation risk. Monitor real-time generation closely and consider intra-day revisions if conditions change significantly."""
    
    def _fallback_daily_report(self, forecast_data, schedule_data, plant_info):
        """Fallback daily report"""
        return f"""Daily Operations Report - {plant_info['name']}

Scheduled Generation: {schedule_data['total_scheduled_energy']:.2f} MWh
Risk Level: {schedule_data.get('risk_level', 'Medium')}
Expected Penalty: ₹{schedule_data['expected_penalty']:,.0f}

The plant is scheduled for optimal performance with risk mitigation measures in place. Continue monitoring weather conditions and generation output."""
