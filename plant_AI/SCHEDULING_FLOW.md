# PlantShield AI - Scheduling Flow Explanation

## Overview
PlantShield AI uses a sophisticated Monte Carlo simulation-based approach to generate risk-aware day-ahead schedules for renewable energy plants.

## Complete Flow: Forecasting → Simulation → Scheduling

### Step 1: Weather Data Collection
- System fetches weather forecast for next 24 hours from Open-Meteo API
- Data includes: temperature, wind speed, cloud cover, solar radiation
- Hourly data points (24 hours)

### Step 2: ML-Based Power Forecasting
- Pre-trained ML model (Random Forest for Wind, Gradient Boosting for Solar) predicts generation
- Input: Weather features + time features
- Output: Hourly power generation forecast (24 values)
- Each hourly value is replicated into 4 blocks of 15 minutes = **96 blocks total**

### Step 3: Monte Carlo Simulation (100 Scenarios)
**Purpose**: Quantify uncertainty and risk in the forecast

**Process**:
1. Generate 100 different scenarios by adding realistic forecast errors to the base forecast
2. Forecast errors are:
   - Normally distributed (mean=0, std=10% of capacity)
   - Temporally correlated (errors persist across time blocks)
   - Bounded by physical limits (0 to plant capacity)

3. For each scenario, calculate deviation penalties using DSM rules:
   - 0-5% deviation: No penalty
   - 5-10% deviation: ₹2/kWh on excess deviation
   - >10% deviation: ₹4/kWh on excess deviation

4. Test different conservative factors (85% to 100% of forecast)
5. Find optimal factor that minimizes expected penalty across all scenarios

**Output**:
- Expected penalty (₹)
- Risk probability (chance of >5% deviation)
- Optimal conservative factor
- Distribution of outcomes

### Step 4: Schedule Generation
**YES - Scheduling happens AFTER simulation**

The simulation determines the optimal conservative factor, then:
1. Apply this factor to the base forecast
2. Generate final schedule: `scheduled_power = forecast × optimal_factor`
3. Create 96 time blocks (15-minute intervals) for the day
4. Each block has:
   - Exact time (HH:MM format)
   - Scheduled power (MW)
   - Forecasted power (MW)
   - Risk metrics

### Step 5: Database Storage
- Save all 96 blocks to database
- Store simulation results
- Link to plant and date

### Step 6: Grid Submission
- The 96-block schedule is ready for submission to grid operator
- Format complies with DSM (Deviation Settlement Mechanism) requirements
- Includes risk analysis and expected penalties

## Key Points

### Why Simulation Before Scheduling?
1. **Risk Quantification**: Understand uncertainty in forecast
2. **Optimal Conservatism**: Find best balance between revenue and penalties
3. **Informed Decision**: Schedule based on statistical analysis, not just point forecast
4. **Penalty Minimization**: Expected penalty is minimized across all possible outcomes

### 15-Minute Block Structure
- Indian grid requires 96 blocks per day (24 hours × 4 blocks/hour)
- Each block = 15 minutes
- Block 0: 00:00-00:15
- Block 1: 00:15-00:30
- ...
- Block 95: 23:45-24:00

### Conservative Scheduling
- Never schedule 100% of forecast (too risky)
- Typical optimal factor: 90-95%
- Accounts for forecast uncertainty
- Reduces penalty risk

## Example Timeline

```
User clicks "Generate Schedule"
    ↓
1. Fetch weather data (2 seconds)
    ↓
2. ML model predicts hourly generation (0.5 seconds)
    ↓
3. Convert to 96 15-min blocks (instant)
    ↓
4. Run Monte Carlo simulation (3-4 seconds)
   - Generate 100 scenarios
   - Calculate penalties for each
   - Find optimal conservative factor
    ↓
5. Generate final schedule using optimal factor (instant)
   - Apply factor to forecast
   - Create 96 time blocks
    ↓
6. Save to database (0.5 seconds)
    ↓
7. Return schedule + risk analysis to user
```

**Total Time**: ~5-7 seconds

## Risk-Aware Decision Making

The simulation provides:
- **Expected Penalty**: Average penalty across all scenarios
- **Risk Probability**: Likelihood of significant deviation
- **Worst Case**: Maximum penalty in pessimistic scenarios
- **Best Case**: Minimum penalty in optimistic scenarios

This allows plant operators to:
- Understand financial risk
- Make informed scheduling decisions
- Adjust strategy based on risk tolerance
- Comply with grid regulations

---

**PlantShield AI** - Protecting your plant from deviation penalties through intelligent risk-aware scheduling.
