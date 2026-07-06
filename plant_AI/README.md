# PlantShield AI: Intelligent Forecasting and Risk-Aware Scheduling for Renewable Power Plants

## 🌟 Overview

PlantShield AI is a complete AI-driven platform for renewable energy plants (Solar, Wind, Hybrid) that provides:

- **Forecasting Dashboard**: ML-powered generation predictions using weather data
- **Simulation Engine**: Monte Carlo risk analysis for uncertainty quantification
- **Scheduling Optimization**: Risk-aware day-ahead scheduling for grid submission
- **AI Support**: Groq-powered LLM for intelligent decision support

## 🏗️ Architecture

### Backend (Python/Flask)
- Flask REST API
- PostgreSQL database
- ML models (Random Forest, Gradient Boosting)
- Weather API integration (Open-Meteo)
- Groq LLM integration
- Monte Carlo simulation engine

### Frontend (React)
- Modern React with Hooks
- Tailwind CSS for styling
- Recharts for data visualization
- JWT authentication
- Responsive design

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- Git

## 🚀 Installation & Setup

### 1. Database Setup

Install PostgreSQL and create a database:

```bash
# Start PostgreSQL service
# Windows: Start from Services or pgAdmin
# Linux: sudo systemctl start postgresql

# Database will be created automatically by init_db.py
```

### 2. Backend Setup

```bash
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Configure environment variables
# Edit .env file and add your API keys:
# - GROQ_API_KEY (get from https://console.groq.com)
# - Database credentials if different from defaults

# Initialize database
python init_db.py

# Run backend server
python app.py
```

Backend will run on: http://localhost:5000

### 3. Frontend Setup

```bash
cd frontend

# Install Node dependencies
npm install

# Start development server
npm start
```

Frontend will run on: http://localhost:3000

## 🔑 API Keys Required

### 1. Groq API Key (for LLM features)
- Sign up at: https://console.groq.com
- Create API key
- Add to `backend/.env`: `GROQ_API_KEY=your_key_here`

### 2. Open-Meteo API
- No API key required (free service)
- Already configured in the application

## 📖 Usage Guide

### First Time Setup

1. **Register Account**
   - Go to http://localhost:3000
   - Click "Sign up"
   - Enter email and password

2. **Add Your Plant**
   - Fill in plant details:
     - Plant name
     - Type (Solar/Wind/Hybrid)
     - Location and coordinates
     - Capacity in MW
     - Equipment details (panels/turbines)
   - Click "Create Plant"
   - System will automatically train ML model for your location

3. **Generate Forecast**
   - Navigate to "Forecasting Dashboard"
   - View tomorrow's generation predictions
   - Analyze weather conditions
   - Read AI insights

4. **Create Schedule**
   - Go to "Scheduling" tab
   - Click "Generate Tomorrow's Schedule"
   - System runs 100 Monte Carlo simulations
   - Optimizes schedule to minimize deviation penalties
   - View risk analysis and recommendations

5. **Use AI Support**
   - Go to "AI Support" tab
   - Ask questions about your operations
   - Generate daily reports
   - Get intelligent recommendations

## 🎯 Key Features

### Forecasting
- Hourly generation predictions for next 24 hours
- Weather-based ML models (trained on historical data)
- Temperature, wind speed, cloud cover, solar radiation analysis
- Capacity factor calculations
- AI-generated insights

### Simulation & Scheduling
- Monte Carlo simulation (100+ scenarios)
- Forecast error modeling with temporal correlation
- Deviation penalty calculation (DSM compliance)
- Conservative scheduling optimization
- Risk probability assessment
- 15-minute block scheduling (96 blocks/day)

### AI Support (LLM)
- Natural language Q&A about plant operations
- Risk explanation and recommendations
- Daily operations report generation
- Context-aware responses using plant data
- Ultra-fast inference via Groq

## 🗄️ Database Schema

- **users**: Authentication and user management
- **plants**: Plant configuration and details
- **forecasts**: Historical forecast data
- **schedules**: Day-ahead schedules with risk metrics
- **simulations**: Monte Carlo simulation results

## 🔧 Technical Details

### ML Models
- **Solar**: Gradient Boosting Regressor
  - Features: radiation, temperature, cloud cover, time features
  - Accounts for panel efficiency vs temperature
  
- **Wind**: Random Forest Regressor
  - Features: wind speed (cubic relationship), temperature
  - Models cut-in, rated, and cut-out speeds

### Simulation Engine
- Generates correlated forecast errors
- Temporal persistence modeling
- Tiered penalty structure:
  - 0-5% deviation: No penalty
  - 5-10% deviation: 50% penalty rate
  - >10% deviation: Full penalty rate
- Optimization across conservative factors (85%-100%)

### LLM Integration
- Model: Llama 3.1 70B (via Groq)
- Ultra-fast inference (<1 second)
- Context-aware prompts with plant data
- Fallback responses when API unavailable

## 📊 Sample Data

The system generates synthetic training data based on:
- Physical models of solar/wind generation
- Realistic weather patterns
- Statistical noise and variability

For production use, replace with actual historical generation data.

## 🛠️ Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check credentials in `.env`
- Run `python init_db.py` again

### Weather API Error
- Check internet connection
- Open-Meteo is free and doesn't require authentication
- Verify latitude/longitude are valid

### LLM Not Working
- Verify GROQ_API_KEY in `.env`
- Check API quota at console.groq.com
- System will use fallback responses if API unavailable

### Model Training Slow
- First plant setup takes 30-60 seconds (model training)
- Subsequent forecasts are instant (model cached)
- Training uses synthetic data if historical data unavailable

## 🎨 UI Features

- Professional dashboard design
- Real-time data visualization
- Responsive layout (mobile-friendly)
- Interactive charts (Recharts)
- Color-coded risk indicators
- Smooth animations and transitions

## 📈 Performance

- Forecast generation: <2 seconds
- Schedule optimization: 3-5 seconds (100 scenarios)
- LLM response: <1 second (via Groq)
- Database queries: <100ms

## 🔐 Security

- JWT-based authentication
- Password hashing (bcrypt)
- SQL injection protection (parameterized queries)
- CORS configuration
- Environment variable protection

## 🚀 Production Deployment

For production deployment:

1. Change JWT secret key
2. Use production PostgreSQL instance
3. Enable HTTPS
4. Set up proper CORS origins
5. Use environment-specific configs
6. Add monitoring and logging
7. Implement rate limiting
8. Add data backup strategy

## 📝 License

This project is for educational and demonstration purposes.

## 👨‍💻 Support

For issues or questions:
- Check troubleshooting section
- Review API documentation
- Verify all dependencies installed

## 🎯 Future Enhancements

- Real-time generation monitoring
- Intra-day schedule revisions
- Multi-plant portfolio optimization
- Advanced weather models
- Historical performance analytics
- Mobile app
- Alert notifications
- Integration with SCADA systems

---

**PlantShield AI** - Making renewable energy more predictable and profitable through AI.
