from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import bcrypt
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

from database import get_db_connection
from weather_service import WeatherService
from forecast_model import PowerForecastModel
from simulation_engine import SimulationEngine
from llm_service import LLMService
import numpy as np
import joblib

load_dotenv()

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key')
app.config['JWT_TOKEN_LOCATION'] = ['headers']
app.config['JWT_HEADER_NAME'] = 'Authorization'
app.config['JWT_HEADER_TYPE'] = 'Bearer'
CORS(app)
jwt = JWTManager(app)

# Initialize services
weather_service = WeatherService()
simulation_engine = SimulationEngine(num_scenarios=100)
llm_service = LLMService()

# ==================== AUTH ENDPOINTS ====================

@app.route('/api/test', methods=['GET'])
def test():
    return jsonify({'message': 'API is working'}), 200

@app.route('/api/test-auth', methods=['GET'])
def test_auth():
    user_id = 1
    return jsonify({'message': 'Auth working', 'user_id': user_id}), 200

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400
    
    # Hash password
    password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'INSERT INTO users (email, password_hash) VALUES (?, ?)',
            (email, password_hash)
        )
        user_id = cursor.lastrowid
        conn.commit()
        
        access_token = create_access_token(identity=user_id)
        return jsonify({'access_token': access_token, 'user_id': user_id}), 201
    except Exception as e:
        conn.rollback()
        print(f"Registration error: {e}")
        return jsonify({'error': 'Email already exists'}), 400
    finally:
        cursor.close()
        conn.close()

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, password_hash FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if not user or not bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    access_token = create_access_token(identity=user['id'])
    return jsonify({'access_token': access_token, 'user_id': user['id']}), 200

# ==================== PLANT ENDPOINTS ====================

@app.route('/api/plants', methods=['POST'])
def create_plant():
    # Bypass JWT completely for testing
    user_id = 1
    
    data = request.json
    
    print(f"Creating plant for user {user_id}")
    print(f"Plant data: {data}")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO plants (user_id, plant_name, plant_type, location, latitude, longitude,
                              capacity_mw, num_panels, num_turbines, panel_capacity_kw, turbine_capacity_kw)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_id, data['plant_name'], data['plant_type'], data['location'],
            data['latitude'], data['longitude'], data['capacity_mw'],
            data.get('num_panels'), data.get('num_turbines'),
            data.get('panel_capacity_kw'), data.get('turbine_capacity_kw')
        ))
        
        plant_id = cursor.lastrowid
        conn.commit()
        
        print(f"Plant created with ID: {plant_id}")
        
        # Train model for this plant
        train_model_for_plant(plant_id, data['plant_type'], data['latitude'], 
                             data['longitude'], data['capacity_mw'])
        
        return jsonify({'plant_id': plant_id, 'message': 'Plant created successfully'}), 201
    except Exception as e:
        conn.rollback()
        print(f"Error creating plant: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 400
    finally:
        cursor.close()
        conn.close()

@app.route('/api/plants', methods=['GET'])
def get_plants():
    user_id = 1  # Bypass JWT
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM plants WHERE user_id = ?', (user_id,))
    plants = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(plants), 200

@app.route('/api/plants/<int:plant_id>', methods=['GET'])
def get_plant(plant_id):
    user_id = 1
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM plants WHERE id = ? AND user_id = ?', (plant_id, user_id))
    plant = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if not plant:
        return jsonify({'error': 'Plant not found'}), 404
    
    return jsonify(plant), 200

# ==================== FORECAST ENDPOINTS ====================

@app.route('/api/forecast/<int:plant_id>', methods=['GET'])
def get_forecast(plant_id):
    user_id = 1
    
    try:
        # Get plant details
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM plants WHERE id = ? AND user_id = ?', (plant_id, user_id))
        plant = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not plant:
            return jsonify({'error': 'Plant not found'}), 404
        
        # Get weather forecast
        weather_data = weather_service.get_forecast(plant['latitude'], plant['longitude'], days=2)
        
        if weather_data is None:
            return jsonify({'error': 'Failed to fetch weather data'}), 500
        
        # Load model and predict
        model_path = f"../models/plant_{plant_id}_model.pkl"
        
        if not os.path.exists(model_path):
            train_model_for_plant(plant_id, plant['plant_type'], plant['latitude'], 
                                 plant['longitude'], plant['capacity_mw'])
        
        model = PowerForecastModel(plant['plant_type'])
        model.load_model(model_path)
        
        predictions = model.predict(weather_data, plant['capacity_mw'])
        
        # Prepare response - hourly forecast only
        forecast_data = []
        tomorrow = datetime.now().date() + timedelta(days=1)
        
        for i, row in enumerate(weather_data):
            if row['time'].date() == tomorrow:
                forecast_data.append({
                    'time': row['time'].strftime('%H:%M'),
                    'hour': row['time'].hour,
                    'predicted_power_mw': float(predictions[i]),
                    'temperature': float(row['temperature']),
                    'wind_speed': float(row['wind_speed']),
                    'cloud_cover': float(row['cloud_cover']),
                    'solar_radiation': float(row['direct_radiation'] + row['diffuse_radiation'])
                })
        
        # Also prepare 96 15-minute blocks for scheduling
        forecast_96_blocks = []
        for i, row in enumerate(weather_data):
            if row['time'].date() == tomorrow:
                base_prediction = float(predictions[i])
                hour_time = row['time']
                for block in range(4):
                    block_time = hour_time + timedelta(minutes=block * 15)
                    forecast_96_blocks.append({
                        'time': block_time.strftime('%H:%M'),
                        'block_number': (block_time.hour * 4) + (block_time.minute // 15),
                        'predicted_power_mw': base_prediction
                    })
        
        # Calculate summary statistics
        tomorrow_predictions = [f['predicted_power_mw'] for f in forecast_data]
        peak_hour = forecast_data[np.argmax(tomorrow_predictions)]['hour'] if tomorrow_predictions else 0
        
        summary = {
            'date': tomorrow.strftime('%Y-%m-%d'),
            'peak_generation_mw': max(tomorrow_predictions) if tomorrow_predictions else 0,
            'peak_hour': peak_hour,
            'average_generation_mw': np.mean(tomorrow_predictions) if tomorrow_predictions else 0,
            'total_energy_mwh': sum(tomorrow_predictions) if tomorrow_predictions else 0,
            'capacity_factor': (np.mean(tomorrow_predictions) / plant['capacity_mw'] * 100) if tomorrow_predictions else 0
        }
        
        # Weather summary (single values, not per hour)
        weather_summary = {
            'temp_min': min([f['temperature'] for f in forecast_data]) if forecast_data else 0,
            'temp_max': max([f['temperature'] for f in forecast_data]) if forecast_data else 0,
            'avg_wind_speed': np.mean([f['wind_speed'] for f in forecast_data]) if forecast_data else 0,
            'avg_cloud_cover': np.mean([f['cloud_cover'] for f in forecast_data]) if forecast_data else 0
        }
        
        # Plant location info
        plant_location = {
            'name': plant['location'],
            'latitude': plant['latitude'],
            'longitude': plant['longitude']
        }
        
        # Get LLM explanation
        weather_summary = {
            'temp_min': min([f['temperature'] for f in forecast_data]) if forecast_data else 0,
            'temp_max': max([f['temperature'] for f in forecast_data]) if forecast_data else 0,
            'avg_cloud_cover': np.mean([f['cloud_cover'] for f in forecast_data]) if forecast_data else 0,
            'avg_wind_speed': np.mean([f['wind_speed'] for f in forecast_data]) if forecast_data else 0
        }
        
        plant_info = {
            'type': plant['plant_type'],
            'capacity_mw': plant['capacity_mw'],
            'location': plant['location']
        }
        
        llm_explanation = llm_service.explain_forecast(
            {'predictions': tomorrow_predictions, 'peak_hour': peak_hour},
            weather_summary,
            plant_info
        )
        
        return jsonify({
            'summary': summary,
            'hourly_forecast': forecast_data,
            'forecast_96_blocks': forecast_96_blocks,
            'weather_summary': weather_summary,
            'plant_location': plant_location,
            'llm_insights': llm_explanation
        }), 200
    except Exception as e:
        print(f"Forecast error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

# ==================== SCHEDULING ENDPOINTS ====================

@app.route('/api/schedule/<int:plant_id>', methods=['POST'])
def generate_schedule(plant_id):
    user_id = 1
    
    try:
        # Get plant details
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM plants WHERE id = ? AND user_id = ?', (plant_id, user_id))
        plant = cursor.fetchone()
        
        if not plant:
            cursor.close()
            conn.close()
            return jsonify({'error': 'Plant not found'}), 404
        
        # Get weather forecast
        weather_data = weather_service.get_forecast(plant['latitude'], plant['longitude'], days=2)
        
        if weather_data is None:
            cursor.close()
            conn.close()
            return jsonify({'error': 'Failed to fetch weather data'}), 500
        
        # Load model and predict
        model_path = f"../models/plant_{plant_id}_model.pkl"
        model = PowerForecastModel(plant['plant_type'])
        model.load_model(model_path)
        
        predictions = model.predict(weather_data, plant['capacity_mw'])
        
        # Get tomorrow's predictions (96 blocks of 15 minutes)
        tomorrow = datetime.now().date() + timedelta(days=1)
        tomorrow_predictions = []
        
        for i, row in enumerate(weather_data):
            if row['time'].date() == tomorrow:
                tomorrow_predictions.append(predictions[i])
        
        # Ensure we have 24 hours of data
        if len(tomorrow_predictions) < 24:
            tomorrow_predictions = list(predictions[:24])
        
        # Convert hourly to 15-min blocks (simple replication)
        forecast_15min = []
        for hourly_val in tomorrow_predictions[:24]:
            forecast_15min.extend([hourly_val] * 4)
        
        # Run simulation and optimization
        simulation_results = simulation_engine.run_full_simulation(
            forecast_15min, plant['capacity_mw'], plant['plant_type']
        )
        
        # Save schedule to database
        schedule_date = tomorrow
        for block_idx, scheduled_power in enumerate(simulation_results['schedule']):
            cursor.execute('''
                INSERT INTO schedules (plant_id, schedule_date, time_block, scheduled_power_mw,
                                     forecasted_power_mw, risk_probability, expected_penalty)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                plant_id, schedule_date, block_idx, scheduled_power,
                forecast_15min[block_idx],
                simulation_results['risk_probability'],
                simulation_results['expected_penalty'] / 96
            ))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        # Prepare schedule table - all 96 blocks
        schedule_table = []
        for block_idx in range(96):
            hour = block_idx // 4
            minute = (block_idx % 4) * 15
            
            schedule_table.append({
                'time': f"{hour:02d}:{minute:02d}",
                'block_number': block_idx,
                'scheduled_mw': float(simulation_results['schedule'][block_idx]),
                'forecasted_mw': float(forecast_15min[block_idx]),
                'conservative_factor': float(simulation_results['schedule'][block_idx] / forecast_15min[block_idx]) if forecast_15min[block_idx] > 0 else 1.0
            })
        
        # Get LLM risk explanation
        plant_info = {
            'type': plant['plant_type'],
            'capacity_mw': plant['capacity_mw'],
            'name': plant['plant_name']
        }
        
        schedule_data = {
            'total_scheduled_energy': simulation_results['detailed_report']['total_scheduled_energy'],
            'risk_analysis': simulation_results['detailed_report']['risk_analysis'],
            'date': tomorrow.strftime('%Y-%m-%d'),
            'risk_level': 'High' if simulation_results['risk_probability'] > 0.2 else 'Medium' if simulation_results['risk_probability'] > 0.1 else 'Low',
            'expected_penalty': simulation_results['expected_penalty']
        }
        
        llm_risk_explanation = llm_service.explain_risk(schedule_data, simulation_results, plant_info)
        
        return jsonify({
            'schedule_date': tomorrow.strftime('%Y-%m-%d'),
            'schedule_table': schedule_table,
            'simulation_summary': {
                'total_scheduled_energy_mwh': simulation_results['detailed_report']['total_scheduled_energy'],
                'expected_penalty_inr': simulation_results['expected_penalty'],
                'risk_probability': simulation_results['risk_probability'],
                'average_risk': simulation_results['detailed_report']['average_risk_probability']
            },
            'detailed_analysis': simulation_results['detailed_report']['risk_analysis'],
            'scenarios_sample': simulation_results['scenarios'],
            'llm_insights': llm_risk_explanation
        }), 200
    except Exception as e:
        print(f"Schedule error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/schedule/<int:plant_id>/history', methods=['GET'])
def get_schedule_history(plant_id):
    user_id = 1
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Verify plant ownership
    cursor.execute('SELECT id FROM plants WHERE id = ? AND user_id = ?', (plant_id, user_id))
    if not cursor.fetchone():
        cursor.close()
        conn.close()
        return jsonify({'error': 'Plant not found'}), 404
    
    # Get recent schedules
    cursor.execute('''
        SELECT schedule_date, time_block, scheduled_power_mw, forecasted_power_mw,
               risk_probability, expected_penalty
        FROM schedules
        WHERE plant_id = ?
        ORDER BY schedule_date DESC, time_block ASC
        LIMIT 96
    ''', (plant_id,))
    
    schedules = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(schedules), 200

# ==================== LLM SUPPORT ENDPOINTS ====================

@app.route('/api/llm/ask', methods=['POST'])
def ask_llm():
    user_id = 1
    data = request.json
    question = data.get('question')
    plant_id = data.get('plant_id')
    
    if not question:
        return jsonify({'error': 'Question required'}), 400
    
    # Get context data
    conn = get_db_connection()
    cursor = conn.cursor()
    
    context = {'user_id': user_id}
    
    if plant_id:
        cursor.execute('SELECT * FROM plants WHERE id = ? AND user_id = ?', (plant_id, user_id))
        plant = cursor.fetchone()
        if plant:
            context['plant'] = dict(plant)
            
            # Get latest forecast
            cursor.execute('''
                SELECT * FROM forecasts
                WHERE plant_id = ?
                ORDER BY created_at DESC
                LIMIT 24
            ''', (plant_id,))
            context['recent_forecasts'] = [dict(f) for f in cursor.fetchall()]
            
            # Get latest schedule
            cursor.execute('''
                SELECT * FROM schedules
                WHERE plant_id = ?
                ORDER BY created_at DESC
                LIMIT 24
            ''', (plant_id,))
            context['recent_schedule'] = [dict(s) for s in cursor.fetchall()]
    
    cursor.close()
    conn.close()
    
    # Get LLM response
    answer = llm_service.answer_question(question, context)
    
    return jsonify({'answer': answer}), 200

@app.route('/api/llm/report/<int:plant_id>', methods=['GET'])
def generate_report(plant_id):
    user_id = 1
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get plant
        cursor.execute('SELECT * FROM plants WHERE id = ? AND user_id = ?', (plant_id, user_id))
        plant = cursor.fetchone()
        
        if not plant:
            cursor.close()
            conn.close()
            return jsonify({'error': 'Plant not found'}), 404
        
        # Get latest schedule
        cursor.execute('''
            SELECT schedule_date, SUM(scheduled_power_mw)/4 as total_energy,
                   AVG(risk_probability) as avg_risk, SUM(expected_penalty) as total_penalty
            FROM schedules
            WHERE plant_id = ?
            GROUP BY schedule_date
            ORDER BY schedule_date DESC
            LIMIT 1
        ''', (plant_id,))
        
        schedule_summary = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not schedule_summary:
            return jsonify({'error': 'No schedule data available'}), 404
        
        plant_info = {
            'name': plant['plant_name'],
            'type': plant['plant_type'],
            'capacity_mw': plant['capacity_mw']
        }
        
        forecast_data = {
            'total_energy': schedule_summary['total_energy']
        }
        
        # SQLite returns dates as strings, no need to format
        schedule_data = {
            'date': str(schedule_summary['schedule_date']),
            'total_scheduled_energy': schedule_summary['total_energy'],
            'expected_penalty': schedule_summary['total_penalty'],
            'risk_level': 'High' if schedule_summary['avg_risk'] > 0.2 else 'Medium' if schedule_summary['avg_risk'] > 0.1 else 'Low'
        }
        
        report = llm_service.generate_daily_report(forecast_data, schedule_data, plant_info)
        
        return jsonify({'report': report}), 200
    except Exception as e:
        print(f"Report generation error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

# ==================== HELPER FUNCTIONS ====================

def train_model_for_plant(plant_id, plant_type, latitude, longitude, capacity_mw):
    """Train forecasting model for a plant"""
    print(f"Training model for plant {plant_id}...")
    
    try:
        # Get historical weather data
        historical_data = weather_service.get_training_data(latitude, longitude, days_back=90)
        
        if historical_data is None or len(historical_data) < 100:
            print("Insufficient historical data, using synthetic data")
            # Generate synthetic data for training
            historical_data = []
            for i in range(2000):
                date = datetime.now() - timedelta(hours=i)
                historical_data.append({
                    'time': date,
                    'temperature': np.random.normal(25, 5),
                    'wind_speed': np.random.gamma(2, 3),
                    'cloud_cover': np.random.uniform(0, 100),
                    'direct_radiation': np.random.uniform(0, 800),
                    'diffuse_radiation': np.random.uniform(0, 200)
                })
        
        # Train model
        model = PowerForecastModel(plant_type)
        model.train(historical_data, capacity_mw)
        
        # Save model
        model_path = f"../models/plant_{plant_id}_model.pkl"
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        model.save_model(model_path)
        
        print(f"Model trained and saved for plant {plant_id}")
    except Exception as e:
        print(f"Error training model: {e}")
        import traceback
        traceback.print_exc()

# ==================== MAIN ====================

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
