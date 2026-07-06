# API Keys Configuration Guide

## 🔑 Required API Keys

GridMind AI requires the following API keys to function fully:

### 1. Groq API Key (Required for LLM features)

**Purpose**: Powers the AI Support assistant for intelligent decision support

**How to Get**:
1. Go to https://console.groq.com
2. Sign up for a free account (or log in)
3. Navigate to "API Keys" section
4. Click "Create API Key"
5. Copy the generated key (starts with `gsk_...`)

**Free Tier**:
- ✅ Free tier available
- ✅ Generous rate limits
- ✅ No credit card required for testing

**Configuration**:
```bash
# Open backend/.env file
# Replace this line:
GROQ_API_KEY=your-groq-api-key-here

# With your actual key:
GROQ_API_KEY=gsk_abc123xyz...
```

**Features Enabled**:
- ✅ Forecast explanations
- ✅ Risk analysis insights
- ✅ Question answering
- ✅ Daily report generation
- ✅ Natural language support

**If Not Configured**:
- ⚠️ LLM features will use fallback responses
- ⚠️ Basic functionality still works
- ⚠️ Forecasting and scheduling unaffected

---

### 2. Open-Meteo API (No Key Required)

**Purpose**: Provides weather forecast and historical data

**Configuration**: 
- ✅ Already configured
- ✅ No API key needed
- ✅ Free service
- ✅ No registration required

**Endpoints Used**:
- Forecast: https://api.open-meteo.com/v1/forecast
- Historical: https://archive-api.open-meteo.com/v1/archive

**Features Enabled**:
- ✅ Weather forecasts
- ✅ Historical weather data
- ✅ Temperature, wind, cloud cover
- ✅ Solar radiation data

---

## 📝 Step-by-Step Configuration

### Method 1: Edit .env File Directly

1. Navigate to `backend` folder
2. Open `.env` file in text editor
3. Find line: `GROQ_API_KEY=your-groq-api-key-here`
4. Replace with your actual key
5. Save file

### Method 2: Copy from Example

1. Copy `backend/.env.example` to `backend/.env`
2. Edit the new `.env` file
3. Add your Groq API key
4. Save file

### Method 3: Command Line (Windows)

```bash
cd backend
echo GROQ_API_KEY=gsk_your_actual_key_here >> .env
```

---

## ✅ Verification

### Check Configuration

**Windows Command Prompt**:
```bash
cd backend
type .env
```

**Expected Output**:
```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/gridmind_db
JWT_SECRET_KEY=your-secret-key-change-in-production
GROQ_API_KEY=gsk_abc123xyz...
OPENMETEO_API_URL=https://api.open-meteo.com/v1/forecast
OPENMETEO_HISTORICAL_URL=https://archive-api.open-meteo.com/v1/archive
```

### Test LLM Connection

After starting the backend:

```python
# Test script
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')
print(f"API Key configured: {api_key[:10]}..." if api_key else "No API key found")

try:
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": "Hello"}],
        model="llama-3.1-70b-versatile"
    )
    print("✅ Groq API working!")
except Exception as e:
    print(f"❌ Error: {e}")
```

---

## 🔐 Security Best Practices

### DO:
- ✅ Keep API keys in `.env` file
- ✅ Add `.env` to `.gitignore`
- ✅ Use different keys for dev/prod
- ✅ Rotate keys periodically
- ✅ Use environment variables

### DON'T:
- ❌ Commit API keys to Git
- ❌ Share keys publicly
- ❌ Hardcode keys in source code
- ❌ Use production keys in development
- ❌ Store keys in frontend code

---

## 🚨 Troubleshooting

### "GROQ_API_KEY not set" Warning

**Cause**: API key not configured in `.env` file

**Solution**:
1. Check if `.env` file exists in `backend` folder
2. Verify `GROQ_API_KEY` line is present
3. Ensure no extra spaces around `=`
4. Restart backend server after changes

### "Invalid API Key" Error

**Cause**: Incorrect or expired API key

**Solution**:
1. Verify key copied correctly (no extra spaces)
2. Check key starts with `gsk_`
3. Generate new key from Groq console
4. Update `.env` file

### "Rate Limit Exceeded" Error

**Cause**: Too many API requests

**Solution**:
1. Wait a few minutes
2. Check Groq console for rate limits
3. Upgrade to paid tier if needed
4. Implement request caching (future enhancement)

### LLM Features Not Working

**Symptoms**: 
- Generic responses instead of AI insights
- "LLM service not available" messages

**Solution**:
1. Check API key configuration
2. Verify internet connection
3. Check Groq service status
4. Review backend console logs
5. System will use fallback responses automatically

---

## 📊 API Usage Monitoring

### Groq Console
- View usage: https://console.groq.com
- Check rate limits
- Monitor API calls
- View billing (if applicable)

### Backend Logs
```bash
# Check backend console for:
"LLM Error: ..." - API issues
"Model loaded from ..." - Successful operations
```

---

## 🎯 Quick Reference

| Service | Key Required | Free Tier | Configuration |
|---------|-------------|-----------|---------------|
| Groq LLM | ✅ Yes | ✅ Yes | backend/.env |
| Open-Meteo | ❌ No | ✅ Yes | Pre-configured |
| PostgreSQL | ❌ No | ✅ Yes | Local install |

---

## 💡 Tips

1. **Get Groq Key First**: Before running the application
2. **Test Connection**: Use verification script above
3. **Keep Key Safe**: Never commit to Git
4. **Monitor Usage**: Check Groq console regularly
5. **Fallback Works**: App functions without LLM, just with reduced features

---

## 📞 Support

### Groq API Issues
- Documentation: https://console.groq.com/docs
- Support: https://console.groq.com/support

### Open-Meteo Issues
- Documentation: https://open-meteo.com/en/docs
- No registration needed

### GridMind AI Issues
- Check README.md troubleshooting section
- Review backend console logs
- Verify all dependencies installed

---

## ✅ Configuration Checklist

Before running the application:

- [ ] PostgreSQL installed and running
- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] Groq account created
- [ ] Groq API key obtained
- [ ] API key added to `backend/.env`
- [ ] `.env` file saved
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Frontend dependencies installed (`npm install`)
- [ ] Database initialized (`python init_db.py`)

**Once all checked, run**: `setup_and_run.bat`

---

**Your API keys are the gateway to GridMind AI's intelligent features. Configure them properly for the best experience!**
