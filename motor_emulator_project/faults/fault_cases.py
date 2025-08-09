
from .fault_injection import make_fault_hook

def scenarios():
    yield "no_fault", make_fault_hook(t_fault=10.0, kind="none", magnitude=0.0)
    yield "open_circuit_at_0p2", make_fault_hook(t_fault=0.2, kind="open_circuit", magnitude=0.0)
    yield "voltage_drop_50pct_at_0p2", make_fault_hook(t_fault=0.2, kind="voltage_drop", magnitude=0.5)
    yield "sensor_offset_20radps_at_0p2", make_fault_hook(t_fault=0.2, kind="sensor_offset", magnitude=20.0)
    yield "thermal_derate_50pct_at_0p2", make_fault_hook(t_fault=0.2, kind="thermal_derate", magnitude=0.5)
