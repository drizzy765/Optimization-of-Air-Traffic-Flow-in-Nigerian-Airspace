# ✈️ Nigerian Airspace ATFM Optimization Dashboard

## Overview
This project presents an **Air Traffic Flow Management (ATFM)** optimization tool for Nigerian Airspace, specifically focusing on **Murtala Muhammed International Airport (DNAA)**. It uses a **Mixed-Integer Linear Programming (MILP)** model to minimize the total economic cost of flight delays by strategically shifting delays from airborne holding to ground holding.

## Author
**Angelo Chukwu Nkem**

## Features
- **Interactive Scenarios:** Toggle between "Strict Safety" and "Relaxed Historical" capacity constraints.
- **Dynamic Costing:** Adjust airborne and ground holding cost weights to see real-time economic impacts.
- **Advanced Filtering:** Filter the entire dataset by Airline or Movement type (Arrivals/Departures).
- **KPI Metrics:** View total costs for First-Come-First-Served (FCFS) vs. MILP optimization and the resulting savings.
- **Traffic Density Analysis:** Visual comparison of Scheduled, Actual (Historical), and Optimized (MILP) traffic flow over time.
- **Airline Performance:** Comparative bar charts showing delay distribution across different airlines.

## Mathematical Model
The dashboard visualizes the results of a MILP model that balances:
- **Ground Holding Cost ($C_g$):** The cost of delaying a flight before takeoff.
- **Airborne Holding Cost ($C_a$):** The significantly higher cost of delaying a flight while in the air (fuel, crew, safety risk).

The model ensures that:
$$ \text{Total Cost} = \sum (\text{Ground Delay} \times C_g) + \sum (\text{Air Delay} \times C_a) $$
is minimized subject to airport capacity constraints.

## Getting Started

### Prerequisites
- Python 3.10+
- Virtual Environment (recommended)

### Installation
1. **Clone the repository** (if applicable) or navigate to the project folder.
2. **Set up the virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Linux/macOS
   # OR
   .\venv\Scripts\activate  # On Windows
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Dashboard
Launch the Streamlit application:
```bash
streamlit run dashboard.py
```

## File Structure
- `dashboard.py`: The main Streamlit application script.
- `optimized_flight_results.csv`: Results from the MILP model under strict capacity.
- `relaxed_flight_results.csv`: Results from the MILP model under relaxed capacity.
- `angelodata.ipynb`: The original Jupyter Notebook containing the data processing and MILP model implementation.
- `requirements.txt`: Python dependencies.
