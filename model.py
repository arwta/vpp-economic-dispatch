import pulp
from data import HOURS, BATTERY, DIESEL, COST, generate_solar, generate_wind, generate_load

def build_model():
    # ──────────────────────────────────────────
    # LOAD DATA
    # ──────────────────────────────────────────
    solar  = generate_solar()
    wind   = generate_wind()
    load   = generate_load()

    # ──────────────────────────────────────────
    # CREATE LP PROBLEM
    # ──────────────────────────────────────────
    prob = pulp.LpProblem("VPP_Economic_Dispatch", pulp.LpMinimize)

    # ──────────────────────────────────────────
    # DECISION VARIABLES
    # ──────────────────────────────────────────

    # Power dispatched from each source at each hour (kW)
    p_solar   = [pulp.LpVariable(f"solar_{h}",   lowBound=0, upBound=solar[h])  for h in HOURS]
    p_wind    = [pulp.LpVariable(f"wind_{h}",    lowBound=0, upBound=wind[h])   for h in HOURS]
    p_diesel  = [pulp.LpVariable(f"diesel_{h}",  lowBound=DIESEL["min_output_kw"], upBound=DIESEL["max_output_kw"]) for h in HOURS]

    # Battery charge (+) and discharge (-) at each hour (kW)
    p_charge    = [pulp.LpVariable(f"charge_{h}",    lowBound=0, upBound=BATTERY["max_charge_kw"])    for h in HOURS]
    p_discharge = [pulp.LpVariable(f"discharge_{h}", lowBound=0, upBound=BATTERY["max_discharge_kw"]) for h in HOURS]

    # State of Charge at each hour (kWh)
    soc = [pulp.LpVariable(f"soc_{h}", lowBound=BATTERY["min_soc"], upBound=BATTERY["max_soc"]) for h in HOURS]

    # ──────────────────────────────────────────
    # OBJECTIVE FUNCTION — minimize total cost
    # ──────────────────────────────────────────
    prob += pulp.lpSum(
        COST["diesel_per_kwh"]            * p_diesel[h] +
        COST["solar_per_kwh"]             * p_solar[h]  +
        COST["wind_per_kwh"]              * p_wind[h]   +
        COST["battery_discharge_per_kwh"] * p_discharge[h]
        for h in HOURS
    ), "Total_Cost"

    # ──────────────────────────────────────────
    # CONSTRAINTS
    # ──────────────────────────────────────────

    for h in HOURS:

        # 1. POWER BALANCE — supply must meet demand at every hour
        prob += (
            p_solar[h] + p_wind[h] + p_diesel[h] + p_discharge[h] - p_charge[h] == load[h],
            f"power_balance_{h}"
        )

        # 2. BATTERY SOC DYNAMICS
        if h == 0:
            # First hour: SOC starts from initial value
            prob += (
                soc[h] == BATTERY["initial_soc"] + BATTERY["efficiency"] * p_charge[h] - p_discharge[h],
                f"soc_init_{h}"
            )
        else:
            # Every other hour: SOC carries over from previous hour
            prob += (
                soc[h] == soc[h-1] + BATTERY["efficiency"] * p_charge[h] - p_discharge[h],
                f"soc_update_{h}"
            )

        # 3. BATTERY — cannot charge and discharge at the same time
        #    We enforce this by limiting their sum to max of either limit
        prob += (
            p_charge[h] + p_discharge[h] <= BATTERY["max_charge_kw"],
            f"no_simultaneous_bat_{h}"
        )

    # ──────────────────────────────────────────
    # RETURN PROBLEM + VARIABLES
    # ──────────────────────────────────────────
    return prob, p_solar, p_wind, p_diesel, p_charge, p_discharge, soc, load, solar, wind


if __name__ == "__main__":
    prob, *_ = build_model()
    print("Model built successfully.")
    print(f"Total variables   : {len(prob.variables())}")
    print(f"Total constraints : {len(prob.constraints)}")
