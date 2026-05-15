# Methodology Report: Air Traffic Flow Management (ATFM) Optimization in Nigerian Airspace

## 1. Introduction
This report outlines the methodology used to develop the Air Traffic Flow Management (ATFM) optimization tool for Nigerian airspace. The project applies Mixed-Integer Linear Programming (MILP) to minimize system-wide flight delays and their associated economic costs, with a specific focus on the primary bottleneck nodes: Murtala Muhammed International Airport in Lagos (DNMM) and Nnamdi Azikiwe International Airport in Abuja (DNAA).

## 2. Data Preparation and Preprocessing

### 2.1. Data Ingestion & Cleaning
The foundation of the optimization engine is the historical NAMA flight dataset, spanning from 2015 to 2025. 
- **Anonymization & Cleaning:** Missing airline identifiers were mapped to generic indices ('UNKNOWN'). Missing delay causes for on-time flights were imputed logically to ensure a complete dataset for modeling.
- **Exploratory Data Analysis (EDA):** The data was analyzed to identify the busiest route stations (hubs) and the primary causes of flight delays across the network.

### 2.2. Parameter Extraction
To ensure the Multi-Airport Ground Holding Problem (MAGHP) remains computationally tractable, the continuous flight time data was transformed into a discrete mathematical model:
- **Time Discretization:** Continuous flight arrival and departure times were discretized into standardized 15-minute intervals ($t$). These time slots serve as the index for the decision variables.
- **Capacity Limits ($K_t$):** The operational capacity limits for the bottleneck airports were programmatically extracted by calculating the 95th percentile of historical flight movements per 15-minute slot. For example, the safe limit for Abuja (DNAA) was determined to be 41 flights per interval, and Lagos (DNMM) was set at 50.
- **Problem Window Isolation:** The dataset was analyzed to find the worst days for system-wide delays (e.g., December 6, 2025) to isolate extreme constraint scenarios and prove the model's resilience under heavy load.

## 3. The MILP Optimization Engine

The core of the optimization relies on the "Cost Disparity" theory, acknowledging that airborne holding ($C_a$) is significantly more expensive and dangerous (due to fuel burn, crew time, and safety risks) compared to ground holding ($C_g$).

### 3.1. Parameters and Variables
- **Decision Variable ($x_{f,t}$):** A binary variable representing whether flight $f$ is assigned to time slot $t$.
- **Cost Weights:** Ground holding cost weight ($C_g = 1$) and Airborne holding cost weight ($C_a = 5$).

### 3.2. Objective Function
The Branch-and-Bound algorithm minimizes the total economic delay cost function:
$$ \text{Minimize} \sum (\text{Ground Delay} \times C_g) + \sum (\text{Airborne Delay} \times C_a) $$

### 3.3. Mathematical Constraints
The objective function is minimized subject to three strict constraints:
1. **Assignment Constraint:** Every flight $f$ must be assigned to exactly one time slot $t$.
2. **Causality Constraint:** Flights cannot depart or be scheduled prior to their originally scheduled time slot.
3. **Capacity Constraint:** The total traffic at a specific node (DNMM or DNAA) during any time slot $t$ cannot exceed the safe 95th percentile operational capacity limit ($K_t$).

## 4. Scenario Validation

To demonstrate the algorithmic superiority, the model was tested under two different scenarios, comparing the optimized schedule against the historical First-Come-First-Served (FCFS) controller logic:

### 4.1. Option A: Strict Safety Constraints
When forced to abide by the safe 95th percentile capacity limits, the MILP model proactively issues cheaper ground holds to arriving flights prior to their departure, effectively eliminating dangerous airborne holding. While the raw number of waiting minutes may occasionally rise, the **Total Economic Cost** drops massively. This proves the economic efficiency of prescriptive optimization over reactive human scheduling.

### 4.2. Option B: Relaxed Historical Constraints
To validate the model on a "level playing field", the strict safety constraints were temporarily relaxed to match the unsafe, historical maximums (e.g., 100 flights per slot at DNMM and 86 at DNAA). Under these relaxed conditions, the exact algorithm perfectly fits the schedule with zero cascading delays, demonstrating a 100% reduction in raw delay minutes compared to the FCFS approach.

## 5. Conclusion
By strategically shifting delays from the air to the ground and utilizing Mixed-Integer Linear Programming, the developed ATFM model offers a mathematically sound framework that significantly reduces the economic burden of air traffic congestion in Nigerian airspace while strictly adhering to airport safety limits.
