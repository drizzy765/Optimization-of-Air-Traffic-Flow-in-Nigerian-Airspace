import streamlit as st
import pandas as pd

# 1. Setup the Page
st.set_page_config(page_title="Nigerian Airspace ATFM Optimization", layout="wide")
st.title("✈️ Optimization of Air Traffic Flow in Nigerian Airspace")
st.markdown("**Author:** Angelo Chukwu Nkem | **Model:** Mixed-Integer Linear Programming (MILP)")

# 2. Load the Pre-Solved Data
@st.cache_data
def load_data():
    # Load the results we exported from the Jupyter Notebook
    strict_df = pd.read_csv('optimized_flight_results.csv')
    relaxed_df = pd.read_csv('relaxed_flight_results.csv')
    return strict_df, relaxed_df

strict_df, relaxed_df = load_data()

# 3. Sidebar Controls (The Interactive Part)
st.sidebar.header("Simulation Parameters")

capacity_mode = st.sidebar.radio(
    "Select Capacity Limit Rule:",
    ("Strict Safety (K_t = 41)", "Relaxed Historical (K_t = 86)")
)

if capacity_mode == "Strict Safety (K_t = 41)":
    active_df = strict_df
    milp_delay_col = 'MILP_Delay_Minutes'
    opt_time_col = 'Optimized_Time_Slot'
else:
    active_df = relaxed_df
    milp_delay_col = 'MILP_Delay_Mins_Rel'
    opt_time_col = 'Optimized_Time_Slot_Rel'

st.sidebar.markdown("---")
st.sidebar.header("Filters")
# Filter by Airline
airlines = sorted(active_df['Airline'].unique())
selected_airlines = st.sidebar.multiselect("Select Airlines", airlines, default=airlines)

# Filter by Movement
movements = sorted(active_df['Movement'].unique())
selected_movements = st.sidebar.multiselect("Select Movement Type", movements, default=movements)

# Apply filters
filtered_df = active_df[
    (active_df['Airline'].isin(selected_airlines)) &
    (active_df['Movement'].isin(selected_movements))
].copy()

st.sidebar.markdown("---")
st.sidebar.markdown("### Delay Cost Weights")
c_air = st.sidebar.slider("Airborne Holding Penalty ($C_a$)", min_value=1, max_value=10, value=5)
c_ground = st.sidebar.slider("Ground Holding Penalty ($C_g$)", min_value=1, max_value=5, value=1)

# 4. Math Logic: Calculate Costs dynamically based on sliders
# Calculate FCFS Costs (Assume historical delays are 50% air, 50% ground for simulation)
filtered_df['FCFS_Air_Mins'] = filtered_df['Delay_Minutes'] * 0.5
filtered_df['FCFS_Gnd_Mins'] = filtered_df['Delay_Minutes'] * 0.5
total_fcfs_cost = (filtered_df['FCFS_Air_Mins'].sum() * c_air) + (filtered_df['FCFS_Gnd_Mins'].sum() * c_ground)

# Calculate MILP Costs (MILP actively favors ground holding)
total_milp_cost = (filtered_df[milp_delay_col].sum() * c_ground)

# Calculate Savings
if total_fcfs_cost > 0:
    savings_percent = ((total_fcfs_cost - total_milp_cost) / total_fcfs_cost) * 100
else:
    savings_percent = 0.0

# 5. Dashboard Layout (KPIs)
col1, col2, col3 = st.columns(3)
col1.metric("FCFS Total Cost (Historical)", f"{total_fcfs_cost:,.0f} units")
col2.metric("MILP Total Cost (Optimized)", f"{total_milp_cost:,.0f} units")
col3.metric("Economic Savings", f"{savings_percent:.2f}%")

st.success("Adjust the sliders in the sidebar to see how the MILP model mathematically saves money by keeping planes on the ground!")

# 6. Visualizations
st.markdown("---")
st.header("📊 Traffic & Delay Analysis")

# Traffic Density over time
st.subheader("Traffic Density (Flights per Time Slot)")
# Convert to datetime for proper sorting/plotting
time_col = 'Scheduled_Time_Slot'
filtered_df[time_col] = pd.to_datetime(filtered_df[time_col])
filtered_df['Actual_Time_Slot'] = pd.to_datetime(filtered_df['Actual_Time_Slot'])
filtered_df[opt_time_col] = pd.to_datetime(filtered_df[opt_time_col])

scheduled_traffic = filtered_df.groupby(time_col).size().rename("Scheduled")
actual_traffic = filtered_df.groupby('Actual_Time_Slot').size().rename("Actual (Historical)")
optimized_traffic = filtered_df.groupby(opt_time_col).size().rename("Optimized (MILP)")

traffic_compare = pd.concat([scheduled_traffic, actual_traffic, optimized_traffic], axis=1).fillna(0)
st.line_chart(traffic_compare)

# Delay Breakdown by Airline
st.subheader("Delay Distribution by Airline (Minutes)")
airline_delays = filtered_df.groupby('Airline')[[milp_delay_col, 'Delay_Minutes']].sum()
airline_delays.columns = ['Optimized Delay', 'Historical Delay']
st.bar_chart(airline_delays)