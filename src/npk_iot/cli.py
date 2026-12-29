from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from npk_iot.diagnostics import SensorPacket, assess_packet


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    days = np.arange(0, 29, dtype=float)
    evals = [assess_packet(SensorPacket(day=float(d), temp_c=27.0 + 0.4 * float(d), ph=5.7 + 0.04 * float(d), turbidity_ntu=8.0 + 4.8 * float(d), pump_runtime_s=20.0)) for d in days]
    plt.figure(figsize=(8.4, 4.3), dpi=180)
    plt.plot(days, [e["CRI"] for e in evals], "o-", lw=2, color="#d97706", label="Simulated Clogging Risk Index (CRI)")
    plt.axhline(0.40, color="#eab308", ls="--", label="WARN (0.40)")
    plt.axhline(0.70, color="#dc2626", ls="--", label="CRITICAL (0.70)")
    plt.xlabel("Storage Day")
    plt.ylabel("CRI (0–1)")
    plt.title("NPK Fertilizer IoT 28-Day Diagnostic Telemetry (Simulated)")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    summary = {"project_id": "I-04", "data_origin": "simulated_iot_telemetry", "day28": evals[-1], "first_warn_day": next((e["day"] for e in evals if e["alert"] != "OK"), None)}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# I-04 Verification Report\n\n- **First WARN day:** {summary['first_warn_day']} | **Day-28 CRI:** {evals[-1]['CRI']:.3f} (`{evals[-1]['alert']}`)\n", encoding="utf-8")


if __name__ == "__main__":
    main()
