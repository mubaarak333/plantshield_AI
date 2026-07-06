import requests
from datetime import datetime, timedelta

class WeatherService:
    def __init__(self):
        self.forecast_url = "https://api.open-meteo.com/v1/forecast"
        self.historical_url = "https://archive-api.open-meteo.com/v1/archive"
    
    def get_forecast(self, latitude, longitude, days=2):
        """Get weather forecast for next days"""
        params = {
            'latitude': latitude,
            'longitude': longitude,
            'hourly': 'temperature_2m,windspeed_10m,cloudcover,direct_radiation,diffuse_radiation',
            'forecast_days': days,
            'timezone': 'auto'
        }
        
        try:
            response = requests.get(self.forecast_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Parse hourly data into list of dicts
            hourly = data['hourly']
            result = []
            for i in range(len(hourly['time'])):
                result.append({
                    'time': datetime.fromisoformat(hourly['time'][i].replace('Z', '+00:00')),
                    'temperature': hourly['temperature_2m'][i],
                    'wind_speed': hourly['windspeed_10m'][i],
                    'cloud_cover': hourly['cloudcover'][i],
                    'direct_radiation': hourly['direct_radiation'][i],
                    'diffuse_radiation': hourly['diffuse_radiation'][i]
                })
            
            return result
        except Exception as e:
            print(f"Error fetching forecast: {e}")
            return None
    
    def get_historical_data(self, latitude, longitude, start_date, end_date):
        """Get historical weather data"""
        params = {
            'latitude': latitude,
            'longitude': longitude,
            'start_date': start_date,
            'end_date': end_date,
            'hourly': 'temperature_2m,windspeed_10m,cloudcover,direct_radiation,diffuse_radiation',
            'timezone': 'auto'
        }
        
        try:
            response = requests.get(self.historical_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Parse hourly data
            hourly = data['hourly']
            result = []
            for i in range(len(hourly['time'])):
                result.append({
                    'time': datetime.fromisoformat(hourly['time'][i].replace('Z', '+00:00')),
                    'temperature': hourly['temperature_2m'][i],
                    'wind_speed': hourly['windspeed_10m'][i],
                    'cloud_cover': hourly['cloudcover'][i],
                    'direct_radiation': hourly['direct_radiation'][i],
                    'diffuse_radiation': hourly['diffuse_radiation'][i]
                })
            
            return result
        except Exception as e:
            print(f"Error fetching historical data: {e}")
            return None
    
    def get_training_data(self, latitude, longitude, days_back=90):
        """Get historical data for model training"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days_back)
        
        return self.get_historical_data(
            latitude, 
            longitude, 
            start_date.strftime('%Y-%m-%d'),
            end_date.strftime('%Y-%m-%d')
        )
