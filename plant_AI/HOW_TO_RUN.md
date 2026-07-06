# 🚀 HOW TO RUN GRIDMIND AI

## ✅ Setup Complete!

Your backend is ready. Now follow these steps:

---

## 📋 STEP 1: Install Frontend Dependencies (One-time)

Open Command Prompt and run:

```bash
cd c:\renewable_energy_plant\plant_AI\frontend
npm install
```

This will take 2-3 minutes.

---

## 🚀 STEP 2: Run the Application

### Option A: Double-Click Method (Easiest)

1. Navigate to: `c:\renewable_energy_plant\plant_AI`
2. Double-click: **RUN.bat**
3. Two windows will open (Backend & Frontend)
4. Wait 15 seconds
5. Open browser: http://localhost:3000

### Option B: Manual Method

**Terminal 1 - Backend:**
```bash
cd c:\renewable_energy_plant\plant_AI\backend
python app.py
```

**Terminal 2 - Frontend (New window):**
```bash
cd c:\renewable_energy_plant\plant_AI\frontend
npm start
```

---

## 🧪 STEP 3: Test the Application

Once browser opens at http://localhost:3000:

### Test 1: Register Account
```
Email: test@gridmind.com
Password: test123
```

### Test 2: Create Solar Plant
```
Plant Name: Delhi Solar Farm
Plant Type: Solar
Location: Delhi, India
Latitude: 28.6139
Longitude: 77.2090
Capacity (MW): 50
Number of Panels: 100000
Panel Capacity (kW): 0.5
Panel Efficiency (%): 18.5
```

Wait 30-60 seconds for model training.

### Test 3: Generate Forecast
- Click "Forecast Dashboard"
- See 24-hour predictions
- View charts and AI insights

### Test 4: Generate Schedule
- Click "Scheduling"
- Click "Generate Schedule"
- See risk analysis and 96 time blocks

### Test 5: AI Support
- Click "AI Support"
- Ask: "Why is solar generation zero at night?"
- Get instant AI response

---

## ✅ Expected Results

✅ Backend running on: http://localhost:5000
✅ Frontend running on: http://localhost:3000
✅ Login page loads
✅ Can register and create plant
✅ Forecasts generate in 2-5 seconds
✅ Schedules generate in 5-10 seconds
✅ AI chat responds in 1-3 seconds

---

## 🐛 Troubleshooting

### Frontend won't install
```bash
cd frontend
npm cache clean --force
npm install
```

### Port already in use
```bash
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Backend errors
Check that backend\.env has:
```
GROQ_API_KEY=your_groq_api_key_here
```

---

## 📊 Quick Test Data

| Plant Type | Location | Latitude | Longitude | Capacity |
|------------|----------|----------|-----------|----------|
| Solar | Delhi | 28.6139 | 77.2090 | 50 MW |
| Wind | Gujarat | 22.3072 | 70.8022 | 100 MW |
| Hybrid | Rajasthan | 26.9124 | 75.7873 | 150 MW |

---

## 🎉 YOU'RE READY!

**Backend**: ✅ Installed & Database Ready
**Frontend**: ⏳ Run `npm install` in frontend folder
**Run**: ✅ Double-click RUN.bat

---

**Next Step**: Install frontend dependencies, then run RUN.bat!
