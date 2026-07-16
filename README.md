# Ductwork Sizing Calculator

A Python/Flask toolkit for HVAC ductwork sizing — round duct sizing by
two standard methods, fittings equivalent-length pressure loss, and
rectangular-to-round equivalent diameter conversion.

## Why this exists

Ductwork sizing requires real fluid mechanics, not just a lookup table —
this tool implements the actual Darcy-Weisbach equation with the
Swamee-Jain friction factor approximation (avoiding the need to solve
the implicit Colebrook-White equation iteratively by hand), giving
genuine engineering-grade results rather than a rough rule of thumb.

## Tools included

### 1. Round Duct Sizing
Two standard sizing methods:
- **Velocity Method** — solve diameter directly for a target velocity
- **Equal Friction Method** — solve diameter via bisection search for a
  target friction rate (Pa/m), using Darcy-Weisbach + Swamee-Jain

Both methods round up to the nearest standard duct size and report the
actual resulting velocity and friction rate at that size, with a
velocity health check (typical range: 4–10 m/s for main ducts).

### 2. Fittings & Pressure Loss
Equivalent-length method for elbows, tees, dampers, and take-offs —
converts fitting counts into additional equivalent duct length, then
computes total pressure loss in Pa, mmWG, and inWG.

### 3. Rectangular Equivalent
Huebscher/ASHRAE formula converting a rectangular duct to its
round-equivalent diameter (for equal friction loss), plus an aspect
ratio check (flags ducts flatter than the typical 4:1 guideline).

**Standard air properties assumed:** density 1.2 kg/m³, viscosity at
~20°C, sea level — not adjusted for altitude/temperature. Material
roughness and fitting L/D ratios are typical industry reference values;
verify against manufacturer data and ASHRAE tables for final design.

## Tech stack

- **Backend:** Python 3, Flask
- **Frontend:** Server-rendered Jinja2 templates (tabbed navigation), vanilla CSS
- **No database, no external services** — pure calculation tool

## Getting started

```bash
git clone https://github.com/<your-username>/duct-sizing-calculator.git
cd duct-sizing-calculator
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5010** in your browser.

## Project structure

```
duct-sizing-calculator/
├── app.py               # Flask routes for all 3 tools
├── calculator.py           # Darcy-Weisbach/Swamee-Jain sizing, fittings, Huebscher formula
├── requirements.txt
└── templates/
    ├── base.html               # Shared layout + tab navigation
    ├── sizing.html              # Round duct sizing (velocity/equal friction)
    ├── fittings.html             # Fittings equivalent length + pressure loss
    └── rectangular.html            # Rectangular-to-round equivalent
```

## Roadmap / possible extensions

- Altitude/temperature-adjusted air properties
- Duct cost estimation (sheet metal weight from dimensions)
- Full duct system network sizing (multiple runs, branch balancing)

## License

MIT — free to use and adapt.
