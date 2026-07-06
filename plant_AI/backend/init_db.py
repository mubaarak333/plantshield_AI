import sqlite3
from dotenv import load_dotenv

load_dotenv()

def init_database():
    # Connect to SQLite database (creates file if not exists)
    conn = sqlite3.connect('gridmind.db')
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create plants table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS plants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            plant_name TEXT NOT NULL,
            plant_type TEXT NOT NULL,
            location TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            capacity_mw REAL NOT NULL,
            num_panels INTEGER,
            num_turbines INTEGER,
            panel_capacity_kw REAL,
            turbine_capacity_kw REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')
    
    # Create forecasts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS forecasts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_id INTEGER,
            forecast_date DATE NOT NULL,
            forecast_time TIMESTAMP NOT NULL,
            predicted_power_mw REAL NOT NULL,
            temperature REAL,
            wind_speed REAL,
            cloud_cover REAL,
            solar_radiation REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (plant_id) REFERENCES plants(id) ON DELETE CASCADE
        )
    ''')
    
    # Create schedules table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schedules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_id INTEGER,
            schedule_date DATE NOT NULL,
            time_block INTEGER NOT NULL,
            scheduled_power_mw REAL NOT NULL,
            forecasted_power_mw REAL NOT NULL,
            risk_probability REAL,
            expected_penalty REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (plant_id) REFERENCES plants(id) ON DELETE CASCADE
        )
    ''')
    
    # Create simulations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS simulations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_id INTEGER,
            simulation_date DATE NOT NULL,
            scenario_number INTEGER NOT NULL,
            time_block INTEGER NOT NULL,
            simulated_power_mw REAL NOT NULL,
            deviation_mw REAL,
            penalty_amount REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (plant_id) REFERENCES plants(id) ON DELETE CASCADE
        )
    ''')
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Database created successfully")
    print("All tables created successfully")

if __name__ == "__main__":
    init_database()
