
def make_fault_hook(t_fault=0.2, kind="none", magnitude=0.5):
    def hook(t, vd, vq, torque_limit, sensors):
        if t < t_fault or kind == "none":
            return vd, vq, torque_limit, sensors
        if kind == "open_circuit":
            return 0.0, 0.0, torque_limit, sensors
        if kind == "voltage_drop":
            f = max(0.0, 1.0 - magnitude)
            return vd * f, vq * f, torque_limit, sensors
        if kind == "sensor_offset":
            sensors = dict(sensors)
            sensors["omega_m"] = sensors.get("omega_m", 0.0) + magnitude
            return vd, vq, torque_limit, sensors
        if kind == "thermal_derate":
            tl = max(0.0, torque_limit * (1.0 - magnitude))
            return vd, vq, tl, sensors
        return vd, vq, torque_limit, sensors
    return hook
