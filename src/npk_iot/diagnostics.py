"""Pydantic telemetry validator, pump safety interlock, and clogging risk index."""
from __future__ import annotations

import numpy as np
from pydantic import BaseModel, Field


class SensorPacket(BaseModel):
    day: float = Field(ge=0.0)
    temp_c: float = Field(ge=0.0, le=70.0)
    ph: float = Field(ge=1.0, le=13.0)
    turbidity_ntu: float = Field(ge=0.0, le=500.0)
    pump_runtime_s: float = Field(ge=0.0)


def assess_packet(pkt: SensorPacket) -> dict[str, object]:
    cri = (
        0.5 * float(np.clip(pkt.turbidity_ntu / 150.0, 0.0, 1.0))
        + 0.3 * float(np.clip((pkt.ph - 5.5) / 2.0, 0.0, 1.0))
        + 0.2 * float(np.clip((pkt.temp_c - 25.0) / 20.0, 0.0, 1.0))
    )
    pump_cutoff = pkt.pump_runtime_s > 65.0
    level = "CRITICAL" if cri >= 0.70 or pump_cutoff else ("WARN" if cri >= 0.40 else "OK")
    return {"day": pkt.day, "CRI": cri, "alert": level, "pump_safety_trip": pump_cutoff}
