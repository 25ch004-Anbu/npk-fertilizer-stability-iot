# `I-04` — Upgrade of Existing NPK Liquid Fertilizer IoT Diagnostic Rig (`E:/KANI-NPK`)

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Control & Automation | **Tier:** Experimental | **Priority Score:** 8.62/10 (Rank #12)  
> **Contribution Class:** `Hardware Upgrade Software Engine` | **Data Provenance:** `simulated_iot_telemetry`

## Engineering Problem
Acid-extracted waste-derived liquid NPK fertilizers precipitate insoluble salts (e.g., phosphates/sulfates/calcium salts) during storage, clogging drip-irrigation emitters and losing nutrient bioavailability — directly studied in user's existing `E:/KANI-NPK` Wokwi prototype!

## Scope & Implementation Summary
Python diagnostic engine, sensor-drift anomaly guard, pump-safety cutoff validator, and simulated MQTT payload evaluator upgrading the E:/KANI-NPK ESP32/Wokwi prototype (pairs with J-04 precipitation kinetics).

## Mathematical Model & Governing Equations
- Clogging risk index: $CRI = 0.5\cdot\mathrm{clip}(NTU/150, 0, 1) + 0.3\cdot\mathrm{clip}((pH - 5.5)/2.0, 0, 1) + 0.2\cdot\mathrm{clip}((T - 25)/20, 0, 1)$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/npk-fertilizer-stability-iot.git
cd npk-fertilizer-stability-iot
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m npk_iot.cli --out-dir results
```

## Repository Layout
```text
npk-fertilizer-stability-iot/
├── src/npk_iot/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- E:/KANI-NPK Wokwi baseline (28-day storage stability & 65 s relay cutoff design).

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/npk-fertilizer-stability-iot`.
