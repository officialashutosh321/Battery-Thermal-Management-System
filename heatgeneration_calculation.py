"""
Cell-level heat generation for the LG M50 (21700) across discharge C-rates.
Model : SPMe + lumped thermal (Bernardi-type heat balance inside PyBaMM)
Params: Chen2020 (LG M50)
Output: heat_generation.csv  ->  used as heat-source input for ANSYS Fluent
"""
import numpy as np
import pandas as pd
import pybamm

C_RATES = [0.5, 1, 2, 3, 4, 5]

param = pybamm.ParameterValues("Chen2020")
nominal_capacity = param["Nominal cell capacity [A.h]"]      # 1C current = this value in A
volume = float(param["Cell volume [m3]"])                    # m3
area = float(param["Cell cooling surface area [m2]"])        # m2

rows = []
for c in C_RATES:
    model = pybamm.lithium_ion.SPMe(options={"thermal": "lumped", "heat of mixing": "false"})
    exp = pybamm.Experiment([f"Discharge at {c}C until 2.5 V"])
    sim = pybamm.Simulation(model, parameter_values=param, experiment=exp)
    sol = sim.solve()

    t = sol["Time [s]"].entries
    q_vol = sol["Volume-averaged total heating [W.m-3]"].entries   # W/m3
    q_avg = np.trapezoid(q_vol, t) / (t[-1] - t[0])                    # time-averaged W/m3

    q_watt = q_avg * volume          # W per cell
    q_flux = q_watt / area           # W/m2 at cell surface
    rows.append({
        "C-rate": c,
        "Current [A]": c * nominal_capacity,
        "Heat gen [W/m3]": round(q_avg, 1),
        "Area [m2]": area,
        "Volume [m3]": volume,
        "Heat transfer [W]": round(q_watt, 4),
        "Heat flux [W/m2]": round(q_flux, 3),
    })
    print(f"{c}C done")

df = pd.DataFrame(rows)
df.to_csv("heat_generation.csv", index=False)
print(df.to_string(index=False))
