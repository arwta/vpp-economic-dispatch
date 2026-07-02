import pulp
from model import build_model
from data import HOURS

def solve():
    # ──────────────────────────────────────────
    # BUILD AND SOLVE
    # ──────────────────────────────────────────
    prob, p_solar, p_wind, p_diesel, p_charge, p_discharge, soc, load, solar, wind = build_model()

    # Solve using default CBC solver (comes with PuLP, no install needed)
    solver = pulp.PULP_CBC_CMD(msg=0)  # msg=0 suppresses solver logs
    prob.solve(solver)

    # ──────────────────────────────────────────
    # CHECK STATUS
    # ──────────────────────────────────────────
    status = pulp.LpStatus[prob.status]
    print(f"\nSolver Status: {status}")

    if status != "Optimal":
        print("No optimal solution found. Check your constraints.")
        return None

    # ──────────────────────────────────────────
    # EXTRACT RESULTS
    # ──────────────────────────────────────────
    results = {
        "status"      : status,
        "total_cost"  : pulp.value(prob.objective),
        "solar"       : [pulp.value(p_solar[h])      for h in HOURS],
        "wind"        : [pulp.value(p_wind[h])        for h in HOURS],
        "diesel"      : [pulp.value(p_diesel[h])      for h in HOURS],
        "charge"      : [pulp.value(p_charge[h])      for h in HOURS],
        "discharge"   : [pulp.value(p_discharge[h])   for h in HOURS],
        "soc"         : [pulp.value(soc[h])           for h in HOURS],
        "load"        : load,
        "solar_avail" : solar,
        "wind_avail"  : wind,
    }

    # ──────────────────────────────────────────
    # PRINT DISPATCH TABLE
    # ──────────────────────────────────────────
    print(f"\nTotal Cost: ₹{results['total_cost']:.2f}")
    print(f"\n{'Hr':<4} {'Load':>6} {'Solar':>7} {'Wind':>7} {'Diesel':>8} {'Chrg':>7} {'Dischrg':>9} {'SOC':>7}")
    print("-" * 62)
    for h in HOURS:
        print(
            f"{h:<4} "
            f"{results['load'][h]:>6.1f} "
            f"{results['solar'][h]:>7.1f} "
            f"{results['wind'][h]:>7.1f} "
            f"{results['diesel'][h]:>8.1f} "
            f"{results['charge'][h]:>7.1f} "
            f"{results['discharge'][h]:>9.1f} "
            f"{results['soc'][h]:>7.1f}"
        )

    return results


if __name__ == "__main__":
    solve()
