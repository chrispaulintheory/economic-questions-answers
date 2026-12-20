# FRB/US Model (PyFRB/US) External Research Resource

## Purpose and Epistemic Role

`PyFRB/US` is the Federal Reserve Board staff's official Python simulation platform for the FRB/US large-scale semi-structural macroeconometric model of the U.S. economy.

Within the Economic Questions and Answers project, `PyFRB/US` is maintained as an **external primary-source reference** for:

1. Inspecting the exact mathematical equations used by Federal Reserve staff (e.g., inflation/Phillips curve specifications, monetary policy rules, fiscal linkages, and expectations mechanisms) rather than relying on textbook caricatures.
2. Running reproducible counterfactual simulations and sensitivity tests (e.g., VAR vs. model-consistent expectations, alternative policy rules, or policy shocks).
3. Accessing the companion quarterly historical U.S. macroeconomic dataset (`HISTDATA.TXT`).

It is **not** an authority on economic reality. Simulation outputs establish conditional implications of the FRB/US equation system (Layers 3–5), not empirical facts (Layer 7). FRB/US is also not a stock-flow consistent (SFC) balance-sheet model and abstracts away institutional settlement and endogenous commercial-bank credit mechanics.

## Upstream Provenance

- **Official page:** https://www.federalreserve.gov/econres/us-models-python.htm
- **PyFRB/US package:** https://www.federalreserve.gov/econres/files/pyfrbus.zip
  - Package version: `1.1.1` (upstream updated: February 11, 2026)
  - Downloaded: December 20, 2026
  - SHA-256: `4db159a78d6a22fa361c25ea09f14dfdf119bb7d60c3c693c1568c16e606c265`
- **Data-only package:** https://www.federalreserve.gov/econres/files/data_only_package.zip
  - Upstream updated: October 13, 2026
  - Downloaded: December 20, 2026
  - SHA-256: `7e6daa93508cb71ea4b82b7d33eaf4713943d18bc5a6be8e4eae610bc62efcf0`

## Local Installation (External to Git)

Upstream files and the Python virtual environment are stored outside this repository in `/Users/chris/frbus/` to preserve upstream independence and avoid committing third-party code and quarterly data updates:

```text
/Users/chris/frbus/
├── downloads/
│   ├── pyfrbus.zip
│   └── data_only_package.zip
├── pyfrbus/                  # Unpacked PyFRB/US 1.1.1 package
│   ├── data/LONGBASE.TXT     # Copied from data_only_package/LONGBASE.TXT
│   ├── demos/                # Official example scripts
│   ├── docs/index.html       # Local HTML documentation
│   └── models/model.xml      # Full FRB/US model equations and variable definitions
├── data_only_package/
│   ├── HISTDATA.TXT          # Complete historical database (CSV)
│   ├── LONGBASE.TXT          # Historical + SEP/model-guided extrapolation (CSV)
│   ├── README.TXT
│   └── eviews_database/
└── .venv/                    # Python 3.14 virtual environment with pyfrbus 1.1.1 installed
```

### Running Python with `PyFRB/US`

Use the dedicated virtual environment interpreter:

```sh
/Users/chris/frbus/.venv/bin/python your_script.py
```

Key files to reference inside scripts:
- Model XML (equations and variable definitions): `/Users/chris/frbus/pyfrbus/models/model.xml`
- Historical-only dataset: `/Users/chris/frbus/data_only_package/HISTDATA.TXT`
- Simulation baseline dataset: `/Users/chris/frbus/pyfrbus/data/LONGBASE.TXT`

## Critical Data Boundary Warning

Verified on the October 13, 2026 data release:

- `HISTDATA.TXT`: **`1968Q1` to `2026Q2`** (234 quarters, 365 columns) — historical data.
- `LONGBASE.TXT`: **`1962Q1` to `2176Q3`** (859 quarters, 366 columns) — historical data merged with a mechanical extrapolation following FOMC Summary of Economic Projections (SEP) medians and long-run model convergence.

**Never treat quarters after `2026Q2` in `LONGBASE.TXT` as historical data or as official FOMC/Fed staff forecasts.** For empirical work, use `HISTDATA.TXT` (or slice `LONGBASE.TXT` strictly to the historical sample).

## Verification Smoke Test

Verified on December 20, 2026 using `/Users/chris/frbus/.venv/bin/python` (Python 3.14, `pyfrbus==1.1.1`, `pandas==2.3.3`, `numpy==2.5.5`, `scipy==1.18.1`, `symengine==0.16.0`, `sympy==1.3`):

- Configuration: `demos/example1.py` baseline (`start = 2040Q1`, `end = 2045Q4`, surplus ratio targeting `dfpdbt = 0`, `dfpsrp = 1`, +100 bp shock to `rffintay_aerr` in `2040Q1`).
- Result: Solver converged cleanly (exit code `0`):
  - `rff`: Q0 `+1.0001`, Q4 `+0.3608`, min `-0.2350`, max `+1.0001`
  - `xgap`: Q0 `+0.0009`, Q4 `-0.5504`, min `-0.6062`, max `+0.0530`
  - `picxfe`: Q0 `+0.0000`, Q4 `-0.0302`, min `-0.0342`, max `+0.0000`
  - `lur`: Q0 `-0.0003`, Q4 `+0.2350`, min `-0.0003`, max `+0.2610`

*Note:* Initial loading of `model.xml` compiles the symbolic model and Jacobian via `symengine`, which takes roughly 2–3 minutes on first run.

## Refreshing Quarterly Data

When the Federal Reserve publishes a newer `data_only_package.zip`:

1. Download the updated archive to `/Users/chris/frbus/downloads/data_only_package.zip` and record its new release date and SHA-256 checksum here.
2. Re-unpack into `/Users/chris/frbus/` and copy the updated `LONGBASE.TXT` to `/Users/chris/frbus/pyfrbus/data/LONGBASE.TXT`.
3. Re-check the last historical quarter in `HISTDATA.TXT` and update the Data Boundary section above.
