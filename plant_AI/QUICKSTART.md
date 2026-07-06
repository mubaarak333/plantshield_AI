# GridMind AI - Quick Start Guide

## ⚡ Fast Setup (5 minutes)

### Prerequisites Check
- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 16+ installed (`node --version`)
- [ ] PostgreSQL installed and running
- [ ] Git installed

### Step 1: Get API Key (2 minutes)
1. Go to https://console.groq.com
2. Sign up / Log in
3. Create new API key
4. Copy the key

### Step 2: Configure (1 minute)
1. Open `backend\.env`
2. Replace `your-groq-api-key-here` with your actual Groq API key
3. Save file

### Step 3: Run Setup Script (2 minutes)
```bash
# Double-click this file:
setup_and_run.bat

# Or run from command line:
cd c:\renewable_energy_plant\plant_AI
setup_and_run.bat
```

This will:
- Install all Python packages
- Install all Node packages
- Create database and tables
- Start backend server (port 5000)
- Start frontend server (port 3000)

### Step 4: Use the Application
1. Browser will open automatically at http://localhost:3000
2. Click "Sign up" to create account
3. Fill in your plant details
4. Start forecasting!

## 🎯 First Time Usage

### Create Your First Plant
1. **Plant Name**: e.g., "Sunrise Solar Farm"
2. **Type**: Choose Solar, Wind, or Hybrid
3. **Location**: e.g., "Rajasthan, India"
4. **Coordinates**: 
   - Latitude: 26.9124 (example)
   - Longitude: 75.7873 (example)
   - Tip: Use Google Maps to get exact coordinates
5. **Capacity**: Total plant capacity in MW (e.g., 50)
6. **Equipment Details**: Number of panels/turbines

### Generate First Forecast
1. Go to "Forecasting Dashboard"
2. System automatically fetches weather data
3. ML model predicts tomorrow's generation
4. View hourly breakdown and AI insights

### Create First Schedule
1. Go to "Scheduling" tab
2. Click "Generate Tomorrow's Schedule"
3. Wait 5 seconds for simulation
4. View optimized schedule and risk analysis

### Ask AI Assistant
1. Go to "AI Support" tab
2. Try: "Why is tomorrow's forecast lower?"
3. Or: "What are the main risk factors?"
4. Generate daily report

## 🔧 Troubleshooting

### "Database connection failed"
```bash
# Check if PostgreSQL is running
# Windows: Open Services, find PostgreSQL, click Start
# Or use pgAdmin to start the server
```

### "Module not found" error
```bash
cd backend
pip install -r requirements.txt
```

### "npm command not found"
```bash
# Install Node.js from https://nodejs.org
# Restart command prompt after installation
```

### Frontend won't start
```bash
cd frontend
npm install
npm start
```

### Backend won't start
```bash
cd backend
pip install -r requirements.txt
python app.py
```

## 📍 Sample Coordinates for Testing

### India
- Rajasthan Solar: 26.9124, 75.7873
- Gujarat Wind: 22.2587, 71.1924
- Tamil Nadu Wind: 9.9252, 78.1198

### USA
- California Solar: 35.1495, -119.4179
- Texas Wind: 32.7767, -96.7970

### Europe
- Spain Solar: 37.3891, -5.9845
- Germany Wind: 53.5511, 9.9937

## 🎨 UI Navigation

### Top Bar
- Plant selector dropdown
- Add Plant button
- Logout button

### Tabs
- **Forecasting Dashboard**: View predictions
- **Scheduling**: Generate and view schedules
- **AI Support**: Chat with AI assistant

## 💡 Tips

1. **First plant setup takes 30-60 seconds** (model training)
2. **Use real coordinates** for accurate weather data
3. **Generate schedule after viewing forecast** for best results
4. **Ask AI specific questions** for better responses
5. **Check risk probability** before submitting schedules

## 🚀 Next Steps

After basic setup:
1. Add multiple plants
2. Compare different locations
3. Experiment with capacity values
4. Generate daily reports
5. Analyze risk patterns

## 📞 Need Help?

Check:
1. README.md for detailed documentation
2. Console logs for error messages
3. Database connection settings in .env
4. API key configuration

## 🎯 Success Checklist

- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] Database connected
- [ ] Account created
- [ ] First plant added
- [ ] Forecast generated
- [ ] Schedule created
- [ ] AI assistant responding

---

**You're all set! Start optimizing your renewable energy operations with GridMind AI.**
