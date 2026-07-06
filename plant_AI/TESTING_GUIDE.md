# Testing Guide - GridMind AI

## Quick Start Testing

### 1. Setup (One-time)

```bash
# Run setup script
setup.bat

# Edit backend\.env and add your Groq API key
# GROQ_API_KEY=gsk_your_key_here
```

### 2. Start Application

```bash
# Run start script
start.bat
```

This will open:
- Backend: http://localhost:5000
- Frontend: http://localhost:3000

### 3. Test Registration & Login

**Register New Account:**
1. Open http://localhost:3000
2. Click "Sign Up" or "Register"
3. Enter email: `test@gridmind.com`
4. Enter password: `test123`
5. Click Register

**Login:**
1. Email: `test@gridmind.com`
2. Password: `test123`
3. Click Login

### 4. Create Test Plant

Use these sample plant configurations:

#### Solar Plant (Delhi)
```
Plant Name: Delhi Solar Farm
Plant Type: Solar
Location: Delhi, India
Latitude: 28.6139
Longitude: 77.2090
Capacity (MW): 50
Number of Panels: 100000
Panel Capacity (kW): 0.5
```

#### Wind Plant (Gujarat)
```
Plant Name: Gujarat Wind Farm
Plant Type: Wind
Location: Kutch, Gujarat
Latitude: 22.3072
Longitude: 70.8022
Capacity (MW): 100
Number of Turbines: 50
Turbine Capacity (kW): 2000
```

#### Hybrid Plant (Rajasthan)
```
Plant Name: Rajasthan Hybrid Plant
Plant Type: Hybrid
Location: Jaisalmer, Rajasthan
Latitude: 26.9124
Longitude: 75.7873
Capacity (MW): 150
Number of Panels: 80000
Panel Capacity (kW): 0.5
Number of Turbines: 30
Turbine Capacity (kW): 3000
```

### 5. Test Forecasting Dashboard

1. Navigate to "Forecast Dashboard"
2. Click "Generate Forecast" or it loads automatically
3. Verify you see:
   - ✓ Hourly generation chart (24 hours)
   - ✓ Weather data (temperature, cloud cover, radiation/wind)
   - ✓ Summary statistics (peak, average, total energy)
   - ✓ AI explanation from Groq LLM

**Expected Results:**
- Solar: Peak generation around 12:00-14:00
- Wind: Variable throughout day
- Hybrid: Combined pattern

### 6. Test Scheduling

1. Navigate to "Scheduling" page
2. Click "Generate Schedule"
3. Wait 5-10 seconds for simulation (100 scenarios)
4. Verify you see:
   - ✓ 96 time blocks (15-minute intervals)
   - ✓ Schedule vs Forecast comparison chart
   - ✓ Risk probability analysis
   - ✓ Expected penalty calculation
   - ✓ AI risk explanation from LLM

**Expected Results:**
- Schedule slightly lower than forecast (conservative)
- Risk probability: 5-20% (typical)
- Expected penalty: ₹10,000 - ₹50,000

### 7. Test AI Support

1. Navigate to "Support" page
2. Try these questions:

**Sample Questions:**
```
- Why is wind forecasting more difficult than solar?
- What causes deviation penalties?
- How does cloud cover affect solar generation?
- Explain the scheduling process
- What is Monte Carlo simulation?
- Why is my risk probability high?
```

3. Click "Generate Daily Report"
4. Verify LLM provides intelligent responses

### 8. Test Multiple Plants

1. Create 2-3 different plants
2. Switch between plants in dashboard
3. Verify each plant has:
   - ✓ Independent forecasts
   - ✓ Separate schedules
   - ✓ Own trained ML model

## API Testing (Optional)

### Test Backend Directly

```bash
# Health check
curl http://localhost:5000/api/health

# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"api@test.com\",\"password\":\"test123\"}"

# Login (save token)
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"api@test.com\",\"password\":\"test123\"}"

# Get plants (use token from login)
curl http://localhost:5000/api/plants \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## Troubleshooting

### Backend Issues

**Error: "Module not found"**
```bash
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

**Error: "Database locked"**
```bash
# Delete and recreate database
del backend\gridmind.db
cd backend
python init_db.py
```

**Error: "GROQ_API_KEY not set"**
```bash
# Edit backend\.env
# Add: GROQ_API_KEY=gsk_your_key_here
```

### Frontend Issues

**Error: "Cannot connect to backend"**
- Ensure backend is running on port 5000
- Check backend terminal for errors
- Verify CORS is enabled

**Error: "npm install failed"**
```bash
cd frontend
rmdir /s /q node_modules
npm cache clean --force
npm install
```

### Model Training Issues

**Error: "Failed to fetch weather data"**
- Check internet connection
- Verify latitude/longitude are valid
- OpenMeteo API might be temporarily down

**Slow model training:**
- First plant creation takes 30-60 seconds (normal)
- Model is cached for subsequent forecasts
- Uses synthetic data if historical data unavailable

## Performance Benchmarks

Expected performance on typical hardware:

| Operation | Time | Notes |
|-----------|------|-------|
| Registration | <1s | Database insert |
| Plant Creation | 30-60s | Includes model training |
| Forecast Generation | 2-5s | Weather API + ML prediction |
| Schedule Generation | 5-10s | 100 Monte Carlo scenarios |
| LLM Response | 1-3s | Groq ultra-fast inference |

## Sample Test Workflow

```
1. Register account (10 seconds)
2. Create solar plant (60 seconds - model training)
3. Generate forecast (3 seconds)
4. Review forecast dashboard (manual)
5. Generate schedule (8 seconds)
6. Review risk analysis (manual)
7. Ask AI questions (2 seconds each)
8. Generate daily report (2 seconds)

Total automated time: ~85 seconds
Total with manual review: ~5 minutes
```

## Success Criteria

✅ All features working:
- [x] User registration and login
- [x] Plant creation with model training
- [x] Weather data fetching (OpenMeteo)
- [x] ML forecasting (24-hour predictions)
- [x] Monte Carlo simulation (100 scenarios)
- [x] Risk-aware scheduling (96 blocks)
- [x] LLM explanations (Groq)
- [x] Interactive charts and visualizations

✅ Data accuracy:
- [x] Forecasts within realistic ranges
- [x] Schedules slightly conservative
- [x] Risk probabilities 5-25%
- [x] Penalties calculated correctly

✅ UI/UX:
- [x] Professional dashboard design
- [x] Responsive layout
- [x] Real-time data updates
- [x] Clear visualizations

## Known Limitations

1. **Synthetic Training Data**: Uses physics-based synthetic data instead of real historical generation
2. **Simplified Power Curves**: Uses basic solar/wind power models
3. **Single User Session**: No multi-user concurrency testing
4. **Local Database**: SQLite for simplicity (use PostgreSQL for production)
5. **No Real-time Updates**: Forecasts are static (no intra-day revisions)

## Next Steps for Production

1. Replace synthetic data with real historical generation
2. Implement real-time monitoring and alerts
3. Add intra-day schedule revisions
4. Integrate with SCADA systems
5. Deploy to cloud (AWS/Azure)
6. Add user roles and permissions
7. Implement data backup and recovery
8. Add performance analytics dashboard

## Support

If you encounter issues:
1. Check this guide first
2. Review backend terminal for errors
3. Check browser console for frontend errors
4. Verify all dependencies installed
5. Ensure API keys are configured

## Test Data Cleanup

To reset and start fresh:

```bash
# Delete database
del backend\gridmind.db

# Delete trained models
rmdir /s /q models

# Reinitialize
cd backend
python init_db.py
cd ..
```

---

**Happy Testing! 🚀**
