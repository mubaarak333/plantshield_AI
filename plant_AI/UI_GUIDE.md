# GridMind AI - User Interface Guide

## 🎨 Complete UI Walkthrough

This guide shows you what to expect at each step of using GridMind AI.

---

## 1. Login Page (First Screen)

**URL**: http://localhost:3000/login

**What You'll See**:
```
┌─────────────────────────────────────────┐
│         ⚡ GridMind AI                  │
│  Intelligent Forecasting & Risk-Aware   │
│         Scheduling                       │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │         Sign In                    │ │
│  │                                    │ │
│  │  Email Address                     │ │
│  │  [you@example.com            ]    │ │
│  │                                    │ │
│  │  Password                          │ │
│  │  [••••••••                   ]    │ │
│  │                                    │ │
│  │  [      Sign In      ]            │ │
│  │                                    │ │
│  │  Don't have an account? Sign up   │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

**Features**:
- Clean, modern design
- Gradient background (blue theme)
- GridMind AI logo (lightning bolt icon)
- Email and password fields
- Link to registration page
- Responsive layout

---

## 2. Registration Page

**URL**: http://localhost:3000/register

**What You'll See**:
```
┌─────────────────────────────────────────┐
│         ⚡ GridMind AI                  │
│       Create your account               │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │         Sign Up                    │ │
│  │                                    │ │
│  │  Email Address                     │ │
│  │  [you@example.com            ]    │ │
│  │                                    │ │
│  │  Password                          │ │
│  │  [••••••••                   ]    │ │
│  │                                    │ │
│  │  Confirm Password                  │ │
│  │  [••••••••                   ]    │ │
│  │                                    │ │
│  │  [   Create Account   ]           │ │
│  │                                    │ │
│  │  Already have an account? Sign in │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

**Features**:
- Password confirmation
- Validation messages
- Error alerts (if passwords don't match)
- Auto-redirect to plant setup after registration

---

## 3. Plant Setup Page

**URL**: http://localhost:3000/setup-plant

**What You'll See**:
```
┌──────────────────────────────────────────────────────┐
│  🏭 Setup Your Plant                                 │
│  Configure your renewable energy plant details       │
│                                                       │
│  ┌────────────────────────────────────────────────┐ │
│  │  Plant Name                                    │ │
│  │  [Sunrise Solar Farm                      ]   │ │
│  │                                                │ │
│  │  Plant Type                                    │ │
│  │  ┌──────┐  ┌──────┐  ┌──────┐               │ │
│  │  │  ☀️  │  │  💨  │  │  🏭  │               │ │
│  │  │Solar │  │ Wind │  │Hybrid│               │ │
│  │  └──────┘  └──────┘  └──────┘               │ │
│  │                                                │ │
│  │  Location                                      │ │
│  │  [Rajasthan, India                        ]   │ │
│  │                                                │ │
│  │  Latitude          Longitude                  │ │
│  │  [26.9124    ]    [75.7873           ]       │ │
│  │                                                │ │
│  │  Total Capacity (MW)                          │ │
│  │  [50                                      ]   │ │
│  │                                                │ │
│  │  Number of Solar Panels                       │ │
│  │  [100000                                  ]   │ │
│  │                                                │ │
│  │  Panel Capacity (kW)                          │ │
│  │  [0.5                                     ]   │ │
│  │                                                │ │
│  │  [  Create Plant  ]  [ Skip for now ]        │ │
│  └────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────┘
```

**Features**:
- Visual plant type selector (Solar/Wind/Hybrid)
- Location and coordinates input
- Capacity configuration
- Equipment details (panels/turbines)
- Skip option (can add later)
- Form validation

**After Submission**:
- Shows "Setting up plant..." message
- Backend trains ML model (30-60 seconds)
- Auto-redirects to dashboard

---

## 4. Main Dashboard

**URL**: http://localhost:3000/dashboard

**Navigation Bar**:
```
┌────────────────────────────────────────────────────────────┐
│ ⚡ GridMind AI    [Sunrise Solar Farm ▼]  [+ Add Plant]  [Logout] │
└────────────────────────────────────────────────────────────┘
```

**Tab Navigation**:
```
┌────────────────────────────────────────────────────────────┐
│  📊 Forecasting Dashboard  │  📅 Scheduling  │  💬 AI Support  │
└────────────────────────────────────────────────────────────┘
```

**Features**:
- Plant selector dropdown (switch between plants)
- Add Plant button
- Logout button
- Three main tabs
- Sticky navigation (stays on top when scrolling)

---

## 5. Forecasting Dashboard Tab

**What You'll See**:

### Summary Cards (Top Row)
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ Peak Gen     │ │ Average Gen  │ │ Total Energy │ │ Capacity     │
│ 48.5 MW      │ │ 32.4 MW      │ │ 777.6 MWh    │ │ Factor       │
│ at 12:00     │ │              │ │              │ │ 64.8%        │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
```

### AI Insights Box
```
┌────────────────────────────────────────────────────────────┐
│ 💬 AI Insights                                             │
│                                                             │
│ Tomorrow shows excellent generation potential with peak    │
│ output at noon. Clear skies and optimal temperatures will  │
│ maximize panel efficiency. Monitor cloud cover in early    │
│ morning hours. Expected capacity factor of 65% indicates   │
│ strong performance conditions.                             │
└────────────────────────────────────────────────────────────┘
```

### Hourly Generation Chart
```
┌────────────────────────────────────────────────────────────┐
│ Hourly Generation Forecast                                 │
│                                                             │
│  50 MW ┤                    ╭──╮                           │
│  40 MW ┤                ╭───╯  ╰───╮                       │
│  30 MW ┤            ╭───╯          ╰───╮                   │
│  20 MW ┤        ╭───╯                  ╰───╮               │
│  10 MW ┤    ╭───╯                          ╰───╮           │
│   0 MW ┼────╯                                  ╰────       │
│        └─────────────────────────────────────────────      │
│         0  2  4  6  8 10 12 14 16 18 20 22 24 (Hour)      │
└────────────────────────────────────────────────────────────┘
```

### Weather Charts (Side by Side)
```
┌──────────────────────────┐ ┌──────────────────────────┐
│ Temperature Profile      │ │ Weather Conditions       │
│                          │ │                          │
│  35°C ┤     ╭──╮        │ │  100% ┤                  │
│  30°C ┤   ╭─╯  ╰─╮      │ │   80% ┤  ▄▄              │
│  25°C ┤ ╭─╯      ╰─╮    │ │   60% ┤  ██  ▄▄          │
│  20°C ┼─╯          ╰─   │ │   40% ┤  ██  ██  ▄▄      │
│       └──────────────    │ │   20% ┤  ██  ██  ██      │
│        0  6  12  18  24  │ │    0% ┼──██──██──██──    │
└──────────────────────────┘ └──────────────────────────┘
```

### Detailed Hourly Table
```
┌────────────────────────────────────────────────────────────┐
│ Time  │ Power(MW) │ Temp(°C) │ Wind(m/s) │ Cloud(%) │ Rad │
├────────────────────────────────────────────────────────────┤
│ 00:00 │   0.00    │   18.5   │    3.2    │    15    │  0  │
│ 06:00 │   5.20    │   20.1   │    4.1    │    10    │ 150 │
│ 12:00 │  48.50    │   32.5   │    5.5    │     5    │ 950 │
│ 18:00 │   8.30    │   28.2   │    4.8    │    20    │ 100 │
└────────────────────────────────────────────────────────────┘
```

**Features**:
- Real-time data loading
- Interactive charts (hover for details)
- Color-coded metrics
- Responsive layout
- Professional styling

---

## 6. Scheduling Dashboard Tab

**Initial State** (Before Generation):
```
┌────────────────────────────────────────────────────────────┐
│                    📅 Day-Ahead Scheduling                 │
│                                                             │
│  Generate optimized 15-minute block schedules for grid     │
│  submission. Our AI runs Monte Carlo simulations to        │
│  minimize deviation penalties while maximizing generation  │
│  commitments.                                              │
│                                                             │
│              [▶ Generate Tomorrow's Schedule]              │
└────────────────────────────────────────────────────────────┘
```

**After Generation**:

### Summary Cards
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ Scheduled    │ │ Risk Level   │ │ Expected     │ │ Avg Risk     │
│ Energy       │ │              │ │ Penalty      │ │              │
│ 740.5 MWh    │ │ 8.0% 🟢      │ │ ₹12,500      │ │ 6.0%         │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
```

### AI Risk Analysis
```
┌────────────────────────────────────────────────────────────┐
│ ⚠️ AI Risk Analysis                                        │
│                                                             │
│ Schedule optimized for low risk with 8% deviation         │
│ probability. Conservative approach during peak hours       │
│ reduces penalty exposure. Expected penalty of ₹12,500 is  │
│ within acceptable range. Monitor weather conditions        │
│ closely between 11:00-13:00 for potential revisions.      │
└────────────────────────────────────────────────────────────┘
```

### Schedule vs Forecast Chart
```
┌────────────────────────────────────────────────────────────┐
│ Schedule vs Forecast Comparison                            │
│                                                             │
│  50 MW ┤                    ╭──╮  ← Forecast (dashed)     │
│  40 MW ┤                ╭───╯  ╰───╮                       │
│  30 MW ┤            ╭───╯          ╰───╮                   │
│  20 MW ┤        ╭───╯                  ╰───╮               │
│  10 MW ┤    ╭───╯                          ╰───╮           │
│   0 MW ┼────╯                                  ╰────       │
│        │    ╭──╮  ← Schedule (solid blue)                 │
│        └─────────────────────────────────────────────      │
│         0  2  4  6  8 10 12 14 16 18 20 22 24 (Hour)      │
└────────────────────────────────────────────────────────────┘
```

### Monte Carlo Scenarios
```
┌────────────────────────────────────────────────────────────┐
│ Monte Carlo Simulation Scenarios                           │
│ Showing 10 sample scenarios from 100 total simulations    │
│                                                             │
│  50 MW ┤     (Multiple overlapping gray lines showing     │
│  40 MW ┤      possible generation scenarios)              │
│  30 MW ┤                                                   │
│  20 MW ┤      Blue line = Optimized Schedule              │
│  10 MW ┤                                                   │
│   0 MW ┼────────────────────────────────────────────      │
└────────────────────────────────────────────────────────────┘
```

### Schedule Table
```
┌────────────────────────────────────────────────────────────┐
│ Time  │ Forecast(MW) │ Scheduled(MW) │ Conservative Factor│
├────────────────────────────────────────────────────────────┤
│ 00:00 │     0.00     │     0.00      │      100.0%       │
│ 06:00 │     5.20     │     4.94      │       95.0%       │
│ 12:00 │    48.50     │    46.20      │       95.3%       │
│ 18:00 │     8.30     │     7.90      │       95.2%       │
└────────────────────────────────────────────────────────────┘
```

**Features**:
- One-click schedule generation
- Real-time simulation progress
- Risk color coding (green/yellow/red)
- Multiple visualization types
- Detailed risk breakdown
- Conservative factor analysis

---

## 7. AI Support Tab

**What You'll See**:
```
┌────────────────────────────────────────────────────────────┐
│ 🤖 AI Support Assistant                                    │
│ Powered by Groq + LLM              [📄 Generate Report]   │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────────────────────────────────────────────┐ │
│  │ 🤖 Hello! I'm your AI energy analyst for Sunrise    │ │
│  │    Solar Farm. I can help you understand forecasts, │ │
│  │    analyze risks, and provide operational insights. │ │
│  │    What would you like to know?                     │ │
│  │                                                      │ │
│  │                                          👤 Why is  │ │
│  │                                    tomorrow's       │ │
│  │                                    forecast lower?  │ │
│  │                                                      │ │
│  │ 🤖 Tomorrow's forecast is lower due to increased    │ │
│  │    cloud cover (25% vs 10% today) and slightly     │ │
│  │    lower solar radiation. The temperature is also   │ │
│  │    expected to be 3°C higher, which reduces panel   │ │
│  │    efficiency. This is a normal seasonal variation. │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                             │
│  Quick questions:                                          │
│  [Why is forecast lower?] [Main risk factors?]            │
│  [Schedule conservatively?] [Explain penalty]             │
│                                                             │
│  [Ask me anything about your plant operations...    ] [→] │
└────────────────────────────────────────────────────────────┘
```

**Information Cards**:
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ 💡 Forecast  │ │ ⚠️ Risk      │ │ 📈 Optimization│
│ Insights     │ │ Analysis     │ │ Tips          │
│              │ │              │ │               │
│ Ask about    │ │ Understand   │ │ Get           │
│ generation   │ │ deviation    │ │ recommendations│
│ predictions  │ │ risks and    │ │ for improving │
│ and weather  │ │ penalties    │ │ performance   │
└──────────────┘ └──────────────┘ └──────────────┘
```

**Features**:
- Real-time chat interface
- Quick question buttons
- Message history
- AI typing indicator
- Report generation button
- Context-aware responses
- Natural language understanding

---

## 8. Color Scheme & Design

### Primary Colors
- **Primary Blue**: #0ea5e9 (buttons, links, charts)
- **Success Green**: #10b981 (low risk, positive metrics)
- **Warning Yellow**: #f59e0b (medium risk, caution)
- **Danger Red**: #ef4444 (high risk, errors)
- **Purple**: #8b5cf6 (AI features, LLM)

### Typography
- **Headings**: Bold, large, dark gray
- **Body**: Regular, medium, gray
- **Metrics**: Bold, extra large, colored

### Layout
- **Cards**: White background, rounded corners, shadow
- **Spacing**: Generous padding and margins
- **Grid**: Responsive (1-4 columns based on screen size)

---

## 9. Responsive Design

### Desktop (1920x1080)
- Full 4-column layout
- Large charts
- Side-by-side comparisons
- Maximum data density

### Tablet (768x1024)
- 2-column layout
- Stacked charts
- Readable text
- Touch-friendly buttons

### Mobile (375x667)
- Single column
- Vertical scrolling
- Simplified charts
- Large touch targets

---

## 10. Loading States

**During Data Fetch**:
```
┌────────────────────────────────────┐
│                                    │
│         ⏳ (spinning)              │
│    Loading forecast data...        │
│                                    │
└────────────────────────────────────┘
```

**During Model Training**:
```
┌────────────────────────────────────┐
│                                    │
│         ⏳ (spinning)              │
│    Setting up plant...             │
│    Training ML model...            │
│    This may take 30-60 seconds     │
│                                    │
└────────────────────────────────────┘
```

---

## 11. Error States

**API Error**:
```
┌────────────────────────────────────┐
│ ⚠️ Error Loading Forecast          │
│                                    │
│ Failed to load forecast data.     │
│ Please try again.                 │
│                                    │
│ [🔄 Retry]                        │
└────────────────────────────────────┘
```

**Validation Error**:
```
┌────────────────────────────────────┐
│ ⚠️ Passwords do not match          │
└────────────────────────────────────┘
```

---

## 🎨 Design Philosophy

1. **Clean & Modern**: Minimalist design, focus on data
2. **Professional**: Dashboard-quality interface
3. **Intuitive**: Clear navigation, obvious actions
4. **Responsive**: Works on all screen sizes
5. **Accessible**: High contrast, readable fonts
6. **Fast**: Optimized loading, smooth animations
7. **Informative**: Rich data visualization
8. **Helpful**: AI insights, tooltips, guidance

---

**This is what GridMind AI looks like - a professional, production-ready renewable energy management platform!**
