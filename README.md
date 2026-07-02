# VPP Economic Dispatch Optimizer

A Python-based Linear Programming optimizer for a Virtual Power Plant (VPP) that minimizes total generation cost over a 24-hour dispatch horizon across solar, wind, battery storage, and diesel sources.

---

## Problem Statement

A Virtual Power Plant aggregates distributed energy resources (DERs) and dispatches them optimally to meet load demand at minimum cost. This project formulates the economic dispatch problem as a Linear Program (LP) and solves it using the CBC solver via PuLP.

**Objective:** Minimize total generation cost over 24 hours

**Decision Variables:**
- Power dispatched from solar, wind, and diesel at each hour (kW)
- Battery charge and discharge at each hour (kW)
- Battery state of charge at each hour (kWh)

**Constraints:**
- Power balance: supply = demand at every hour
- Generation limits: each source bounded by its capacity
- Battery SOC dynamics: SOC carries over hour to hour
- Battery SOC limits: never fully drained or overcharged
- No simultaneous charge and discharge

---

## Resources Modeled

| Source  | Capacity   | Cost (₹/kWh) |
|---------|------------|--------------|
| Solar   | 50 kW peak | 0 (free)     |
| Wind    | 10–40 kW   | 0 (free)     |
| Diesel  | 60 kW max  | 15           |
| Battery | 100 kWh    | 1 (degradation) |

---

## Results (Base Case)

- **Total Cost:** ₹4088.18
- **Solver Status:** Optimal
- **Renewable Contribution:** Solar + Wind cover demand during daylight and low-load hours
- **Diesel Usage:** Limited to morning ramp (hours 6–8) and evening peak (hours 17–23)
- **Battery:** Charges during midday solar surplus, discharges during evening peak to offset diesel

![VPP Results](vpp_results.png)

---

## Project Structure

```
vpp_optimizer/
├── data.py          # Input parameters: solar/wind/load profiles, battery specs, costs
├── model.py         # PuLP LP formulation: variables, objective, constraints
├── solve.py         # Runs CBC solver, extracts and prints results
├── plot.py          # Generates 4-panel matplotlib visualization
├── main.py          # Entry point: runs solver + plots in one command
├── requirements.txt # Python dependencies
└── vpp_results.png  # Output plot (generated on run)
```

---

## How to Run

**1. Clone the repo**
```bash
git clone https://github.com/yourusername/vpp-economic-dispatch.git
cd vpp-economic-dispatch
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run**
```bash
python main.py
```

---

## Tech Stack

- **Python 3.x**
- **PuLP** — LP formulation and CBC solver interface
- **Matplotlib** — Visualization
- **NumPy** — Solar/wind profile generation

---

## Key Concepts

- **Economic Dispatch** — Optimal allocation of generation resources to meet demand at minimum cost
- **Virtual Power Plant (VPP)** — Aggregation of distributed energy resources controlled as a single entity
- **Linear Programming (LP)** — Optimization technique used when objective and constraints are linear
- **State of Charge (SOC)** — Energy stored in battery at any given time
- **CBC Solver** — Open-source LP/MIP solver bundled with PuLP

---

## Author

* **Aaradhya Rawat**  
  * GitHub: [@arwta](https://github.com/arwta)
  * Linkedin: [Aaradhya Rawat](www.linkedin.com/in/aaradhya-rawat)

