# Battery-Thermal-Management-System

# Battery Thermal Management System for a 14S3P Li-ion Pack

Design, simulation and experimental work on thermal management of a 42-cell (14S3P) LG M50 (21700) battery pack, carried out as an internship at the Department of Electrical Engineering, IIT Kharagpur (May–July 2026).

**Pack target:** ~50 V nominal, ~15 A continuous

## Workflow

| Stage | Tool | What was done |
|---|---|---|
| Design | SolidWorks | 14S3P layout with arithmetic-progression cell spacing (28.10 mm at edges → 29.90 mm at mid-row), layered cell model (TIM wrap, CPCM, Al casing) |
| Heat modelling | PyBaMM | Per-cell heat generation for 0.5C–5C discharge (`heat_generation.py`) |
| Simulation | ANSYS Fluent | Transient conjugate heat transfer: forced air vs bottom-plate liquid cooling with CPCM |
| Hardware | Orion BMS 2.0, cell/pack cycler | BMS integration, thermistor harness, hotspot mapping, sensor selection, fan cooling |

## Key results

- Liquid cooling (with CPCM) stabilised the pack at **302.8 K**; forced air reached **309 K and was still climbing**
- Cycler testing identified the **negative terminal** as the hottest zone (ahead of positive terminal and mid-body)
- Thermocouples selected for terminal-level sensing; Orion BMS (thermistor-only) handles pack monitoring

> **Note:** the simulated pack has graded cell spacing, while the physically built pack has the cells in direct contact. Simulation and experiment are therefore not a like-for-like validation yet.

## Run the heat-generation script

```bash
pip install -r requirements.txt
python heat_generation.py
```

Uses the `Chen2020` (LG M50) parameter set, SPMe + lumped thermal model. For each C-rate it outputs time-averaged volumetric heat generation (W/m³), heat per cell (W) and surface heat flux (W/m²) to `heat_generation.csv`. These values were used as heat-source inputs in ANSYS Fluent.

Model choice (SPMe vs DFN), averaging method and PyBaMM version all change the numbers, so results will differ slightly from the report.



## Tools

SolidWorks · ANSYS Fluent · PyBaMM (Python) · Orion BMS 2.0 · Battery cell/pack cycler

## Author

Ashutosh Sahoo — M.Tech, IIT Kharagpur
