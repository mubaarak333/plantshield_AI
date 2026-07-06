import numpy as np
import pandas as pd
from datetime import datetime, timedelta

class SimulationEngine:
    def __init__(self, num_scenarios=100):
        self.num_scenarios = num_scenarios
        self.deviation_penalty_rate = 2000  # Rs per MW deviation
        
    def generate_forecast_errors(self, forecasts, plant_type='solar'):
        """Generate realistic forecast error scenarios"""
        # Fix random seed for reproducible demo results
        np.random.seed(42)
        
        # Historical forecast error statistics
        if plant_type == 'solar':
            # Solar typically has lower error during clear days
            error_std = 0.08  # 8% standard deviation
            error_mean = -0.02  # slight negative bias
        else:  # wind
            # Wind has higher uncertainty
            error_std = 0.15  # 15% standard deviation
            error_mean = 0.0
        
        # Generate correlated errors (errors persist across time)
        errors = np.random.normal(error_mean, error_std, (self.num_scenarios, len(forecasts)))
        
        # Add temporal correlation
        for i in range(1, len(forecasts)):
            errors[:, i] = 0.7 * errors[:, i-1] + 0.3 * errors[:, i]
        
        return errors
    
    def simulate_scenarios(self, forecasts, capacity_mw, plant_type='solar'):
        """Run Monte Carlo simulation for forecast uncertainty"""
        forecasts_array = np.array(forecasts)
        errors = self.generate_forecast_errors(forecasts_array, plant_type)
        
        # Generate actual generation scenarios
        scenarios = []
        for i in range(self.num_scenarios):
            scenario_generation = forecasts_array * (1 + errors[i])
            scenario_generation = np.clip(scenario_generation, 0, capacity_mw)
            scenarios.append(scenario_generation)
        
        return np.array(scenarios)
    
    def calculate_deviation_penalty(self, scheduled, actual):
        """Calculate DSM penalty for deviation"""
        deviation = abs(scheduled - actual)
        
        # Tiered penalty structure
        if deviation <= 0.05 * scheduled:  # Within 5%
            penalty = 0
        elif deviation <= 0.10 * scheduled:  # 5-10%
            penalty = deviation * self.deviation_penalty_rate * 0.5
        else:  # Above 10%
            penalty = deviation * self.deviation_penalty_rate
        
        return penalty
    
    def optimize_schedule(self, forecasts, scenarios, capacity_mw):
        """Find optimal schedule that minimizes expected penalty"""
        forecasts_array = np.array(forecasts)
        num_blocks = len(forecasts)
        
        # Verify we have 96 blocks
        print(f"✓ Optimizing schedule for {num_blocks} blocks (should be 96)")
        
        # Test different conservative factors
        conservative_factors = np.linspace(0.85, 1.0, 15)
        best_schedule = None
        min_expected_penalty = float('inf')
        best_risk_prob = 0
        
        for factor in conservative_factors:
            test_schedule = forecasts_array * factor
            test_schedule = np.clip(test_schedule, 0, capacity_mw)
            
            # Calculate expected penalty across all scenarios
            total_penalty = 0
            high_deviation_count = 0
            
            for scenario in scenarios:
                for t in range(num_blocks):
                    penalty = self.calculate_deviation_penalty(test_schedule[t], scenario[t])
                    total_penalty += penalty
                    
                    if abs(test_schedule[t] - scenario[t]) > 0.10 * test_schedule[t]:
                        high_deviation_count += 1
            
            expected_penalty = total_penalty / len(scenarios)
            risk_probability = high_deviation_count / (len(scenarios) * num_blocks)
            
            if expected_penalty < min_expected_penalty:
                min_expected_penalty = expected_penalty
                best_schedule = test_schedule
                best_risk_prob = risk_probability
        
        print(f"✓ Optimal schedule generated: {len(best_schedule)} blocks")
        return best_schedule, min_expected_penalty, best_risk_prob
    
    def generate_schedule_report(self, forecasts, schedule, scenarios, capacity_mw):
        """Generate detailed scheduling report"""
        report = {
            'time_blocks': [],
            'forecasts': forecasts.tolist() if isinstance(forecasts, np.ndarray) else forecasts,
            'schedule': schedule.tolist() if isinstance(schedule, np.ndarray) else schedule,
            'risk_analysis': []
        }
        
        for t in range(len(forecasts)):
            # Calculate statistics for this time block
            scenario_values = scenarios[:, t]
            
            deviations = [abs(schedule[t] - actual) for actual in scenario_values]
            penalties = [self.calculate_deviation_penalty(schedule[t], actual) for actual in scenario_values]
            
            risk_info = {
                'time_block': t,
                'forecast_mw': float(forecasts[t]),
                'scheduled_mw': float(schedule[t]),
                'mean_actual': float(np.mean(scenario_values)),
                'std_actual': float(np.std(scenario_values)),
                'p10_actual': float(np.percentile(scenario_values, 10)),
                'p90_actual': float(np.percentile(scenario_values, 90)),
                'expected_deviation': float(np.mean(deviations)),
                'expected_penalty': float(np.mean(penalties)),
                'max_penalty': float(np.max(penalties)),
                'risk_probability': float(np.sum(np.array(deviations) > 0.10 * schedule[t]) / len(deviations))
            }
            
            report['risk_analysis'].append(risk_info)
        
        # Overall statistics
        report['total_expected_penalty'] = sum([r['expected_penalty'] for r in report['risk_analysis']])
        report['average_risk_probability'] = np.mean([r['risk_probability'] for r in report['risk_analysis']])
        report['total_scheduled_energy'] = sum(schedule) / 4  # MWh (15-min blocks)
        
        print(f"✓ Schedule report generated for {len(report['risk_analysis'])} blocks")
        return report
    
    def run_full_simulation(self, forecasts, capacity_mw, plant_type='solar'):
        """Run complete simulation and optimization"""
        print(f"\n{'='*60}")
        print(f"SIMULATION START: {len(forecasts)} forecast blocks")
        print(f"{'='*60}")
        
        # Verify input
        if len(forecasts) != 96:
            print(f"⚠️ WARNING: Expected 96 blocks, got {len(forecasts)}")
        
        # Generate scenarios
        print(f"→ Generating {self.num_scenarios} Monte Carlo scenarios...")
        scenarios = self.simulate_scenarios(forecasts, capacity_mw, plant_type)
        print(f"✓ Generated {scenarios.shape[0]} scenarios × {scenarios.shape[1]} blocks")
        
        # Optimize schedule
        print(f"→ Optimizing schedule across scenarios...")
        optimal_schedule, expected_penalty, risk_prob = self.optimize_schedule(
            forecasts, scenarios, capacity_mw
        )
        
        # Generate report
        print(f"→ Generating detailed risk analysis...")
        report = self.generate_schedule_report(
            np.array(forecasts), optimal_schedule, scenarios, capacity_mw
        )
        
        print(f"{'='*60}")
        print(f"SIMULATION COMPLETE")
        print(f"  Schedule Blocks: {len(optimal_schedule)}")
        print(f"  Expected Penalty: ₹{expected_penalty:,.0f}")
        print(f"  Risk Probability: {risk_prob*100:.1f}%")
        print(f"  Total Energy: {report['total_scheduled_energy']:.1f} MWh")
        print(f"{'='*60}\n")
        
        return {
            'schedule': optimal_schedule.tolist(),
            'expected_penalty': expected_penalty,
            'risk_probability': risk_prob,
            'detailed_report': report,
            'scenarios': scenarios[:10].tolist()  # Return first 10 scenarios for visualization
        }
