# GridMind AI - Installation Checklist

## 📋 Pre-Installation Requirements

### System Requirements
- [ ] Windows 10/11 (or Linux/Mac with modifications)
- [ ] 4GB RAM minimum (8GB recommended)
- [ ] 2GB free disk space
- [ ] Internet connection (for API calls)

### Software Prerequisites
- [ ] Python 3.8 or higher
- [ ] Node.js 16 or higher
- [ ] PostgreSQL 12 or higher
- [ ] Git (optional, for version control)
- [ ] Text editor (VS Code, Notepad++, etc.)

---

## ✅ Installation Steps

### Step 1: Verify Prerequisites

**Check Python**:
```bash
python --version
# Should show: Python 3.8.x or higher
```

**Check Node.js**:
```bash
node --version
# Should show: v16.x.x or higher

npm --version
# Should show: 8.x.x or higher
```

**Check PostgreSQL**:
```bash
psql --version
# Should show: psql (PostgreSQL) 12.x or higher
```

- [ ] Python version verified
- [ ] Node.js version verified
- [ ] PostgreSQL version verified

---

### Step 2: PostgreSQL Setup

**Start PostgreSQL Service**:

**Windows**:
1. Open Services (Win + R, type `services.msc`)
2. Find "PostgreSQL" service
3. Right-click → Start
4. Or use pgAdmin to start server

**Verify PostgreSQL is Running**:
```bash
# Try connecting
psql -U postgres
# Enter password when prompted
# Type \q to exit
```

- [ ] PostgreSQL service started
- [ ] Can connect to PostgreSQL
- [ ] Know postgres user password (default: postgres)

---

### Step 3: Get API Keys

**Groq API Key** (Required for LLM features):
1. Go to: https://console.groq.com
2. Sign up / Log in
3. Navigate to "API Keys"
4. Click "Create API Key"
5. Copy the key (starts with `gsk_`)

- [ ] Groq account created
- [ ] API key obtained
- [ ] API key copied to clipboard

---

### Step 4: Configure Environment

**Edit Backend Configuration**:
1. Navigate to `backend` folder
2. Open `.env` file in text editor
3. Find line: `GROQ_API_KEY=your-groq-api-key-here`
4. Replace with your actual key: `GROQ_API_KEY=gsk_abc123...`
5. Save file

**Verify Configuration**:
```bash
cd backend
type .env
# Should show your actual API key
```

- [ ] `.env` file edited
- [ ] Groq API key added
- [ ] File saved

---

### Step 5: Run Setup Script

**Option A: Double-Click Method**:
1. Navigate to project root folder
2. Double-click `setup_and_run.bat`
3. Wait for installation (2-5 minutes)
4. Two new windows will open (backend and frontend)

**Option B: Command Line Method**:
```bash
cd c:\renewable_energy_plant\plant_AI
setup_and_run.bat
```

**What This Does**:
- Installs Python packages (Flask, scikit-learn, etc.)
- Installs Node packages (React, Tailwind, etc.)
- Creates database and tables
- Starts backend server (port 5000)
- Starts frontend server (port 3000)

- [ ] Setup script executed
- [ ] No error messages
- [ ] Backend window opened
- [ ] Frontend window opened

---

### Step 6: Verify Installation

**Check Backend**:
- [ ] Backend window shows: "Running on http://127.0.0.1:5000"
- [ ] No error messages in backend window
- [ ] Can access: http://localhost:5000/api/plants (should show 401 Unauthorized - this is correct)

**Check Frontend**:
- [ ] Frontend window shows: "Compiled successfully!"
- [ ] Browser opened automatically
- [ ] Can see GridMind AI login page
- [ ] Page loads without errors

**Check Database**:
```bash
# In a new command prompt
psql -U postgres -d gridmind_db -c "\dt"
# Should list 5 tables: users, plants, forecasts, schedules, simulations
```

- [ ] Database created
- [ ] Tables created
- [ ] No database errors

---

## 🎯 First Use Checklist

### Step 7: Create Account

1. Open browser to: http://localhost:3000
2. Click "Sign up"
3. Enter email and password
4. Click "Create Account"

- [ ] Registration page loads
- [ ] Account created successfully
- [ ] Redirected to plant setup

---

### Step 8: Add First Plant

**Fill in Plant Details**:
- Plant Name: e.g., "Test Solar Farm"
- Plant Type: Select "Solar"
- Location: e.g., "Rajasthan, India"
- Latitude: 26.9124 (example)
- Longitude: 75.7873 (example)
- Capacity: 50 (MW)
- Number of Panels: 100000 (optional)
- Panel Capacity: 0.5 (kW, optional)

Click "Create Plant"

**Wait for Model Training** (30-60 seconds):
- Progress shown in backend window
- "Training model for plant 1..."
- "Model trained and saved..."

- [ ] Plant form filled
- [ ] Plant created successfully
- [ ] Model training completed
- [ ] Redirected to dashboard

---

### Step 9: Test Forecasting

1. Click "Forecasting Dashboard" tab
2. Wait for data to load (2-5 seconds)
3. Verify you see:
   - Summary cards (Peak, Average, Total, Capacity Factor)
   - AI Insights box
   - Hourly generation chart
   - Weather charts
   - Detailed table

- [ ] Forecast loads successfully
- [ ] Charts display correctly
- [ ] AI insights appear
- [ ] No error messages

---

### Step 10: Test Scheduling

1. Click "Scheduling" tab
2. Click "Generate Tomorrow's Schedule"
3. Wait for simulation (3-5 seconds)
4. Verify you see:
   - Summary cards (Energy, Risk, Penalty)
   - AI Risk Analysis
   - Schedule vs Forecast chart
   - Schedule table

- [ ] Schedule generates successfully
- [ ] Charts display correctly
- [ ] Risk analysis appears
- [ ] No error messages

---

### Step 11: Test AI Support

1. Click "AI Support" tab
2. Type a question: "Why is tomorrow's forecast important?"
3. Click Send or press Enter
4. Wait for response (1-2 seconds)
5. Verify AI responds with relevant answer

- [ ] Chat interface loads
- [ ] Question sent successfully
- [ ] AI response received
- [ ] Response is relevant

---

## 🔧 Troubleshooting Checklist

### Backend Issues

**"Module not found" Error**:
```bash
cd backend
pip install -r requirements.txt
```
- [ ] Dependencies reinstalled

**"Database connection failed"**:
- [ ] PostgreSQL service running
- [ ] Correct password in .env
- [ ] Database created (run `python init_db.py`)

**"Port 5000 already in use"**:
- [ ] Close other applications using port 5000
- [ ] Or change port in app.py

---

### Frontend Issues

**"npm command not found"**:
- [ ] Node.js installed
- [ ] Command prompt restarted after installation

**"Module not found" Error**:
```bash
cd frontend
npm install
```
- [ ] Dependencies reinstalled

**"Port 3000 already in use"**:
- [ ] Close other applications using port 3000
- [ ] Or change port (set PORT=3001 before npm start)

---

### API Issues

**"LLM service not available"**:
- [ ] Groq API key configured in .env
- [ ] API key is valid (check Groq console)
- [ ] Internet connection working
- [ ] Backend restarted after .env changes

**"Weather API failed"**:
- [ ] Internet connection working
- [ ] Latitude/longitude are valid numbers
- [ ] Open-Meteo service is up (check https://open-meteo.com)

---

### Database Issues

**"Table does not exist"**:
```bash
cd backend
python init_db.py
```
- [ ] Database reinitialized

**"Permission denied"**:
- [ ] PostgreSQL user has correct permissions
- [ ] Database URL in .env is correct

---

## 📊 Success Indicators

### Backend Success
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
Database connected successfully
All tables created successfully
```

### Frontend Success
```
Compiled successfully!

You can now view gridmind-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

### Application Success
- ✅ Login page loads
- ✅ Can create account
- ✅ Can add plant
- ✅ Forecast generates
- ✅ Schedule generates
- ✅ AI responds to questions
- ✅ No console errors

---

## 🎉 Installation Complete!

If all checkboxes are marked, your GridMind AI installation is complete and working!

### Next Steps:
1. Explore different plant types (Solar, Wind, Hybrid)
2. Try different locations
3. Generate multiple forecasts
4. Compare scheduling strategies
5. Ask AI various questions
6. Generate daily reports

### Quick Commands:

**Stop Servers**:
- Press Ctrl+C in each window (backend and frontend)

**Restart Servers**:
```bash
# Double-click run.bat
# Or:
cd c:\renewable_energy_plant\plant_AI
run.bat
```

**Reset Database**:
```bash
cd backend
python init_db.py
```

---

## 📞 Need Help?

Check these resources:
1. **README.md** - Comprehensive documentation
2. **QUICKSTART.md** - Quick start guide
3. **API_KEYS_GUIDE.md** - API configuration help
4. **PROJECT_STRUCTURE.md** - Architecture details
5. **API_DOCUMENTATION.md** - API reference

---

## ✅ Final Checklist

- [ ] All prerequisites installed
- [ ] PostgreSQL running
- [ ] API keys configured
- [ ] Setup script completed
- [ ] Backend running (port 5000)
- [ ] Frontend running (port 3000)
- [ ] Account created
- [ ] Plant added
- [ ] Forecast working
- [ ] Scheduling working
- [ ] AI support working
- [ ] No errors in console

**Status**: 🎉 READY TO USE!

---

**Congratulations! GridMind AI is now fully installed and operational.**
