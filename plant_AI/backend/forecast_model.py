import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import os
from datetime import datetime

class PowerForecastModel:
    def __init__(self, plant_type='solar'):
        self.plant_type = plant_type
        self.model = None
        self.scaler = StandardScaler()
        self.feature_columns = []
        
    def prepare_features(self, weather_data, capacity_mw):
        """Prepare features from weather data (list of dicts)"""
        features = []
        
        for row in weather_data:
            time = row['time']
            hour = time.hour
            day_of_year = time.timetuple().tm_yday
            month = time.month
            
            # Time features
            sin_hour = np.sin(2 * np.pi * hour / 24)
            cos_hour = np.cos(2 * np.pi * hour / 24)
            sin_day = np.sin(2 * np.pi * day_of_year / 365)
            cos_day = np.cos(2 * np.pi * day_of_year / 365)
            
            if self.plant_type == 'solar':
                total_radiation = row['direct_radiation'] + row['diffuse_radiation']
                clear_sky_index = total_radiation / (1000 + 1) if total_radiation > 0 else 0
                temp_radiation_interaction = row['temperature'] * total_radiation
                
                features.append([
                    row['temperature'], row['cloud_cover'], row['direct_radiation'],
                    row['diffuse_radiation'], total_radiation, clear_sky_index,
                    temp_radiation_interaction, hour, sin_hour, cos_hour, sin_day, cos_day
                ])
            else:  # wind
                wind_speed_squared = row['wind_speed'] ** 2
                wind_speed_cubed = row['wind_speed'] ** 3
                wind_temp_interaction = row['wind_speed'] * row['temperature']
                
                features.append([
                    row['wind_speed'], wind_speed_squared, wind_speed_cubed,
                    row['temperature'], wind_temp_interaction, row['cloud_cover'],
                    hour, sin_hour, cos_hour, sin_day, cos_day
                ])
        
        return np.array(features)
    
    def generate_synthetic_training_data(self, weather_data, capacity_mw, num_samples=2000):
        """Generate synthetic power output data"""
        features = self.prepare_features(weather_data, capacity_mw)
        
        if self.plant_type == 'solar':
            # Solar power generation model
            power = []
            for i, row in enumerate(weather_data):
                total_rad = row['direct_radiation'] + row['diffuse_radiation']
                base_power = (total_rad / 1000 * capacity_mw * (1 - row['cloud_cover'] / 100 * 0.7))
                temp_factor = 1 - (row['temperature'] - 25) * 0.004
                temp_factor = max(0.7, min(1.1, temp_factor))
                p = base_power * temp_factor
                # Zero power at night
                if row['time'].hour < 6 or row['time'].hour > 18:
                    p = 0
                power.append(max(0, min(capacity_mw, p)))
        else:  # wind
            power = []
            cut_in, rated, cut_out = 3, 12, 25
            for row in weather_data:
                ws = row['wind_speed']
                if ws < cut_in or ws >= cut_out:
                    p = 0
                elif ws < rated:
                    p = capacity_mw * ((ws - cut_in) / (rated - cut_in)) ** 3
                else:
                    p = capacity_mw
                power.append(max(0, min(capacity_mw, p)))
        
        # Add noise
        power = np.array(power)
        noise = np.random.normal(0, capacity_mw * 0.05, len(power))
        power = np.clip(power + noise, 0, capacity_mw)
        
        return features, power
    
    def train(self, weather_data, capacity_mw):
        """Train the forecasting model"""
        X, y = self.generate_synthetic_training_data(weather_data, capacity_mw)
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        if self.plant_type == 'solar':
            self.model = GradientBoostingRegressor(n_estimators=200, learning_rate=0.1, max_depth=5, random_state=42)
        else:
            self.model = RandomForestRegressor(n_estimators=200, max_depth=15, random_state=42)
        
        self.model.fit(X_train_scaled, y_train)
        
        train_score = self.model.score(X_train_scaled, y_train)
        test_score = self.model.score(X_test_scaled, y_test)
        
        print(f"{self.plant_type.upper()} Model - Train R²: {train_score:.4f}, Test R²: {test_score:.4f}")
        
        return train_score, test_score
    
    def predict(self, weather_data, capacity_mw):
        """Predict power generation"""
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        X = self.prepare_features(weather_data, capacity_mw)
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        
        # Clip to capacity
        predictions = np.clip(predictions, 0, capacity_mw)
        
        # For solar plants, enforce zero generation at night
        if self.plant_type == 'solar':
            for i, row in enumerate(weather_data):
                hour = row['time'].hour
                if hour < 6 or hour > 18:
                    predictions[i] = 0.0
        
        return predictions
    
    def save_model(self, filepath):
        """Save trained model"""
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'plant_type': self.plant_type
        }
        joblib.dump(model_data, filepath)
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath):
        """Load trained model"""
        model_data = joblib.load(filepath)
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.plant_type = model_data['plant_type']
        print(f"Model loaded from {filepath}")
