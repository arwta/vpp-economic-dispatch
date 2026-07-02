import numpy as np

# ──────────────────────────────────────────
# TIME
# ──────────────────────────────────────────
HOURS = list(range(24))  # 0 to 23

# ──────────────────────────────────────────
# SOLAR PROFILE (kW) — peaks at noon
# ──────────────────────────────────────────
def generate_solar():
    profile = []
    for h in HOURS:
        if 6 <= h <= 18:
            value = 50 * np.sin(np.pi * (h - 6) / 12)  # max 50 kW
        else:
            value = 0.0
        profile.append(round(value, 2))
    return profile

# ──────────────────────────────────────────
# WIND PROFILE (kW) — random but bounded
# ──────────────────────────────────────────
def generate_wind():
    np.random.seed(42)  # fixed seed so results are reproducible
    profile = np.random.uniform(low=10, high=40, size=24)  # 10–40 kW
    return [round(v, 2) for v in profile]

# ──────────────────────────────────────────
# LOAD DEMAND PROFILE (kW) — typical residential/commercial curve
# ──────────────────────────────────────────
def generate_load():
    # Low at night, morning peak, dip at afternoon, evening peak
    base = [30, 28, 27, 26, 27, 30,   # 00:00 – 05:00
            40, 55, 65, 60, 58, 57,   # 06:00 – 11:00
            60, 62, 58, 55, 57, 65,   # 12:00 – 17:00
            75, 80, 70, 60, 50, 38]   # 18:00 – 23:00
    return base

# ──────────────────────────────────────────
# BATTERY SPECS
# ──────────────────────────────────────────
BATTERY = {
    "capacity_kwh": 100,        # total energy capacity
    "max_charge_kw": 30,        # max charging rate
    "max_discharge_kw": 30,     # max discharging rate
    "efficiency": 0.90,         # round-trip efficiency
    "initial_soc": 50,          # starting state of charge (kWh)
    "min_soc": 10,              # minimum SOC (kWh) — never fully drain
    "max_soc": 95,              # maximum SOC (kWh) — never fully charge
}

# ──────────────────────────────────────────
# DIESEL GENERATOR SPECS
# ──────────────────────────────────────────
DIESEL = {
    "max_output_kw": 60,        # max generation capacity
    "min_output_kw": 0,         # can be off
    "cost_per_kwh": 15,         # ₹15 per kWh (fuel + maintenance)
}

# ──────────────────────────────────────────
# GRID / RENEWABLES COST (for reference)
# ──────────────────────────────────────────
COST = {
    "solar_per_kwh": 0,         # zero marginal cost
    "wind_per_kwh": 0,          # zero marginal cost
    "diesel_per_kwh": 15,       # ₹15/kWh
    "battery_discharge_per_kwh": 1,  # small cost to account for degradation
}

# ──────────────────────────────────────────
# QUICK CHECK — print profiles if run directly
# ──────────────────────────────────────────
if __name__ == "__main__":
    solar = generate_solar()
    wind = generate_wind()
    load = generate_load()

    print(f"{'Hour':<6} {'Solar(kW)':<12} {'Wind(kW)':<12} {'Load(kW)':<10}")
    print("-" * 42)
    for h in HOURS:
        print(f"{h:<6} {solar[h]:<12} {wind[h]:<12} {load[h]:<10}")
