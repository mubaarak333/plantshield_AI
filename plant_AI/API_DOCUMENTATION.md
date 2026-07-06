# GridMind AI - API Documentation

Base URL: `http://localhost:5000/api`

## Authentication

All endpoints except `/auth/register` and `/auth/login` require JWT authentication.

Include token in header:
```
Authorization: Bearer <your_jwt_token>
```

---

## 🔐 Authentication Endpoints

### Register User
**POST** `/auth/register`

Create a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response:** `201 Created`
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user_id": 1
}
```

**Errors:**
- `400`: Email already exists or invalid data

---

### Login
**POST** `/auth/login`

Authenticate existing user.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user_id": 1
}
```

**Errors:**
- `401`: Invalid credentials

---

## 🏭 Plant Management Endpoints

### Create Plant
**POST** `/plants`

Add a new renewable energy plant.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "plant_name": "Sunrise Solar Farm",
  "plant_type": "solar",
  "location": "Rajasthan, India",
  "latitude": 26.9124,
  "longitude": 75.7873,
  "capacity_mw": 50.0,
  "num_panels": 100000,
  "panel_capacity_kw": 0.5,
  "num_turbines": null,
  "turbine_capacity_kw": null
}
```

**Plant Types:**
- `solar`: Solar power plant
- `wind`: Wind power plant
- `hybrid`: Solar + Wind hybrid

**Response:** `201 Created`
```json
{
  "plant_id": 1,
  "message": "Plant created successfully"
}
```

**Note:** Model training starts automatically (30-60 seconds)

**Errors:**
- `400`: Invalid data or missing required fields

---

### Get All Plants
**GET** `/plants`

Retrieve all plants for authenticated user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "user_id": 1,
    "plant_name": "Sunrise Solar Farm",
    "plant_type": "solar",
    "location": "Rajasthan, India",
    "latitude": 26.9124,
    "longitude": 75.7873,
    "capacity_mw": 50.0,
    "num_panels": 100000,
    "panel_capacity_kw": 0.5,
    "num_turbines": null,
    "turbine_capacity_kw": null,
    "created_at": "2024-01-15T10:30:00"
  }
]
```

---

### Get Single Plant
**GET** `/plants/{plant_id}`

Retrieve specific plant details.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "plant_name": "Sunrise Solar Farm",
  "plant_type": "solar",
  "location": "Rajasthan, India",
  "latitude": 26.9124,
  "longitude": 75.7873,
  "capacity_mw": 50.0,
  "created_at": "2024-01-15T10:30:00"
}
```

**Errors:**
- `404`: Plant not found

---

## 📊 Forecasting Endpoints

### Get Forecast
**GET** `/forecast/{plant_id}`

Generate power generation forecast for tomorrow.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "summary": {
    "date": "2024-01-16",
    "peak_generation_mw": 48.5,
    "peak_hour": 12,
    "average_generation_mw": 32.4,
    "total_energy_mwh": 777.6,
    "capacity_factor": 64.8
  },
  "hourly_forecast": [
    {
      "time": "2024-01-16 00:00",
      "hour": 0,
      "predicted_power_mw": 0.0,
      "temperature": 18.5,
      "wind_speed": 3.2,
      "cloud_cover": 15.0,
      "solar_radiation": 0.0
    },
    {
      "time": "2024-01-16 06:00",
      "hour": 6,
      "predicted_power_mw": 5.2,
      "temperature": 20.1,
      "wind_speed": 4.1,
      "cloud_cover": 10.0,
      "solar_radiation": 150.0
    },
    {
      "time": "2024-01-16 12:00",
      "hour": 12,
      "predicted_power_mw": 48.5,
      "temperature": 32.5,
      "wind_speed": 5.5,
      "cloud_cover": 5.0,
      "solar_radiation": 950.0
    }
  ],
  "llm_insights": "Tomorrow shows excellent generation potential with peak output at noon. Clear skies and optimal temperatures will maximize panel efficiency. Monitor cloud cover in early morning hours."
}
```

**Process:**
1. Fetches weather forecast from Open-Meteo
2. Loads trained ML model
3. Generates hourly predictions
4. Calculates summary statistics
5. Gets AI insights from LLM

**Errors:**
- `404`: Plant not found
- `500`: Weather API failure or model error

---

## 📅 Scheduling Endpoints

### Generate Schedule
**POST** `/schedule/{plant_id}`

Generate optimized day-ahead schedule with risk analysis.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "schedule_date": "2024-01-16",
  "schedule_table": [
    {
      "time": "00:00",
      "scheduled_mw": 0.0,
      "forecasted_mw": 0.0,
      "conservative_factor": 1.0
    },
    {
      "time": "12:00",
      "scheduled_mw": 46.2,
      "forecasted_mw": 48.5,
      "conservative_factor": 0.95
    }
  ],
  "simulation_summary": {
    "total_scheduled_energy_mwh": 740.5,
    "expected_penalty_inr": 12500.0,
    "risk_probability": 0.08,
    "average_risk": 0.06
  },
  "detailed_analysis": [
    {
      "time_block": 0,
      "forecast_mw": 0.0,
      "scheduled_mw": 0.0,
      "mean_actual": 0.0,
      "std_actual": 0.0,
      "p10_actual": 0.0,
      "p90_actual": 0.0,
      "expected_deviation": 0.0,
      "expected_penalty": 0.0,
      "max_penalty": 0.0,
      "risk_probability": 0.0
    }
  ],
  "scenarios_sample": [
    [0.0, 0.0, 0.0, 5.1, 12.3, 25.4, 38.2, 47.1, 48.5, ...],
    [0.0, 0.0, 0.0, 4.8, 11.9, 24.8, 37.5, 46.3, 47.8, ...]
  ],
  "llm_insights": "Schedule optimized for low risk with 8% deviation probability. Conservative approach during peak hours reduces penalty exposure. Expected penalty of ₹12,500 is within acceptable range."
}
```

**Process:**
1. Generates forecast
2. Runs 100 Monte Carlo simulations
3. Tests different conservative factors (85%-100%)
4. Optimizes to minimize expected penalty
5. Calculates risk metrics
6. Saves schedule to database
7. Gets AI risk analysis

**Time Blocks:**
- 96 blocks per day (15-minute intervals)
- Block 0 = 00:00-00:15
- Block 47 = 11:45-12:00
- Block 95 = 23:45-24:00

**Errors:**
- `404`: Plant not found
- `500`: Forecast or simulation error

---

### Get Schedule History
**GET** `/schedule/{plant_id}/history`

Retrieve recent schedules for a plant.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "schedule_date": "2024-01-16",
    "time_block": 48,
    "scheduled_power_mw": 46.2,
    "forecasted_power_mw": 48.5,
    "risk_probability": 0.08,
    "expected_penalty": 130.2
  }
]
```

**Errors:**
- `404`: Plant not found

---

## 🤖 LLM Support Endpoints

### Ask Question
**POST** `/llm/ask`

Ask AI assistant about plant operations.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "question": "Why is tomorrow's forecast lower than today?",
  "plant_id": 1
}
```

**Response:** `200 OK`
```json
{
  "answer": "Tomorrow's forecast is lower due to increased cloud cover (25% vs 10% today) and slightly lower solar radiation. The temperature is also expected to be 3°C higher, which reduces panel efficiency. This is a normal seasonal variation."
}
```

**Context Provided to LLM:**
- Plant details
- Recent forecasts (last 24 hours)
- Recent schedules
- User question

**Errors:**
- `400`: Missing question
- `500`: LLM API error (falls back to generic response)

---

### Generate Report
**GET** `/llm/report/{plant_id}`

Generate comprehensive daily operations report.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "report": "**Daily Operations Report - Sunrise Solar Farm**\n\nDate: 2024-01-16\n\n**Executive Summary**\nScheduled generation of 740.5 MWh with low risk profile (8% deviation probability). Expected penalty exposure of ₹12,500.\n\n**Generation Forecast**\nPeak generation at 12:00 with 48.5 MW. Clear weather conditions support optimal performance.\n\n**Risk Assessment**\nLow risk level. Conservative scheduling during peak hours minimizes deviation exposure.\n\n**Operational Recommendations**\n- Monitor cloud cover between 10:00-14:00\n- Prepare for potential intra-day revision if conditions change\n- Current schedule balances revenue and risk effectively\n\n**Grid Compliance Status**\nSchedule submitted for 96 time blocks. Expected compliance: 92%."
}
```

**Errors:**
- `404`: Plant not found or no schedule data

---

## 📈 Response Codes

- `200 OK`: Successful request
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid input data
- `401 Unauthorized`: Missing or invalid JWT token
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

---

## 🔄 Rate Limits

Currently no rate limits implemented. For production:
- Authentication: 10 requests/minute
- Forecasting: 60 requests/hour
- Scheduling: 30 requests/hour
- LLM: 100 requests/hour

---

## 🧪 Testing Examples

### Using cURL

**Register:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'
```

**Login:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'
```

**Get Forecast:**
```bash
curl -X GET http://localhost:5000/api/forecast/1 \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Generate Schedule:**
```bash
curl -X POST http://localhost:5000/api/schedule/1 \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### Using Python

```python
import requests

# Login
response = requests.post('http://localhost:5000/api/auth/login', json={
    'email': 'test@example.com',
    'password': 'test123'
})
token = response.json()['access_token']

# Get forecast
headers = {'Authorization': f'Bearer {token}'}
forecast = requests.get('http://localhost:5000/api/forecast/1', headers=headers)
print(forecast.json())
```

### Using JavaScript (Axios)

```javascript
const axios = require('axios');

// Login
const login = await axios.post('http://localhost:5000/api/auth/login', {
  email: 'test@example.com',
  password: 'test123'
});

const token = login.data.access_token;

// Get forecast
const forecast = await axios.get('http://localhost:5000/api/forecast/1', {
  headers: { Authorization: `Bearer ${token}` }
});

console.log(forecast.data);
```

---

## 🔐 Security Notes

1. **JWT Tokens**: Expire after 24 hours (configurable)
2. **Passwords**: Hashed with bcrypt (cost factor 12)
3. **SQL Injection**: Protected via parameterized queries
4. **CORS**: Configured for localhost (update for production)
5. **API Keys**: Store in environment variables, never commit

---

## 📊 Data Models

### User
```python
{
  "id": int,
  "email": str,
  "password_hash": str,
  "created_at": datetime
}
```

### Plant
```python
{
  "id": int,
  "user_id": int,
  "plant_name": str,
  "plant_type": str,  # 'solar', 'wind', 'hybrid'
  "location": str,
  "latitude": float,
  "longitude": float,
  "capacity_mw": float,
  "num_panels": int | null,
  "num_turbines": int | null,
  "panel_capacity_kw": float | null,
  "turbine_capacity_kw": float | null,
  "created_at": datetime
}
```

### Forecast
```python
{
  "id": int,
  "plant_id": int,
  "forecast_date": date,
  "forecast_time": datetime,
  "predicted_power_mw": float,
  "temperature": float,
  "wind_speed": float,
  "cloud_cover": float,
  "solar_radiation": float,
  "created_at": datetime
}
```

### Schedule
```python
{
  "id": int,
  "plant_id": int,
  "schedule_date": date,
  "time_block": int,  # 0-95
  "scheduled_power_mw": float,
  "forecasted_power_mw": float,
  "risk_probability": float,
  "expected_penalty": float,
  "created_at": datetime
}
```

---

**GridMind AI API v1.0** - Complete REST API for renewable energy management
