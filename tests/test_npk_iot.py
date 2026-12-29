from npk_iot.diagnostics import SensorPacket, assess_packet


def test_pump_safety_cutoff_65s():
    r = assess_packet(SensorPacket(day=1.0, temp_c=25.0, ph=5.5, turbidity_ntu=5.0, pump_runtime_s=66.0))
    assert r["pump_safety_trip"] is True
    assert r["alert"] == "CRITICAL"
