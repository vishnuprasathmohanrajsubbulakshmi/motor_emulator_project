
import os
import numpy as np
import pandas as pd
from models.motor_model import MotorParams, InverterInputs, run_sim
from models.cogging_model import single_harmonic
from faults.fault_cases import scenarios

RUNS_DIR = os.path.join(os.path.dirname(__file__), "..", "runs")
os.makedirs(RUNS_DIR, exist_ok=True)

def save_run(name, sol, mp):
    t = sol.t
    id_, iq_, omega_m, theta_e, T_w = sol.y
    torque = 1.5 * mp.p * mp.psi_pm * iq_
    df = pd.DataFrame({
        "t_s": t,
        "id_A": id_,
        "iq_A": iq_,
        "omega_m_radps": omega_m,
        "theta_e_rad": theta_e,
        "T_w_C": T_w,
        "torque_Nm": torque,
    })
    csv_path = os.path.join(RUNS_DIR, f"{name}.csv")
    df.to_csv(csv_path, index=False)
    npz_path = os.path.join(RUNS_DIR, f"{name}.npz")
    np.savez(npz_path, t=t, id=id_, iq=iq_, omega=omega_m, theta=theta_e, Tw=T_w, torque=torque)
    return csv_path, npz_path

def main():
    mp = MotorParams()
    inv = InverterInputs()
    cog_fn = single_harmonic(amplitude=0.05, order=12)

    for name, hook in scenarios():
        print(f"Running scenario: {name}")
        sol = run_sim(t_end=0.5, mp=mp, inv=inv, cog_fn=cog_fn, fault_hook=hook)
        csv_path, npz_path = save_run(name, sol, mp)
        print(f"Saved: {csv_path} and {npz_path}")

if __name__ == "__main__":
    main()
