
from dataclasses import dataclass
import numpy as np
from scipy.integrate import solve_ivp

@dataclass
class MotorParams:
    p: int = 4
    R0: float = 0.05
    Ld: float = 0.00015
    Lq: float = 0.00015
    psi_pm: float = 0.04
    J: float = 0.002
    B: float = 0.0005
    T_load: float = 2.0
    T0: float = 25.0
    alpha_R: float = 0.0039
    C_th: float = 200.0
    R_th: float = 1.0
    T_amb: float = 25.0
    torque_limit: float = 50.0

@dataclass
class InverterInputs:
    vd: float = 0.0
    vq: float = 60.0

def resistance_at_temp(R0, alpha, T, T0):
    return R0 * (1.0 + alpha * (T - T0))

def copper_loss(R_phase, idq):
    id_, iq_ = idq
    return 1.5 * R_phase * (id_**2 + iq_**2)

def spmsm_dq_ode(t, x, mp: MotorParams, inv: InverterInputs, cog_fn, fault_hook):
    id_, iq_, omega_m, theta_e, T_w = x

    vd, vq, torque_limit, sensors = fault_hook(t, inv.vd, inv.vq, mp.torque_limit,
                                              {"omega_m": omega_m, "theta_e": theta_e})

    omega_e = mp.p * omega_m
    R = resistance_at_temp(mp.R0, mp.alpha_R, T_w, mp.T0)

    did_dt = (vd - R * id_ + omega_e * mp.Lq * iq_) / mp.Ld
    diq_dt = (vq - R * iq_ - omega_e * (mp.Ld * id_ + mp.psi_pm)) / mp.Lq

    T_em = 1.5 * mp.p * mp.psi_pm * iq_
    T_em = np.clip(T_em, -torque_limit, torque_limit)

    theta_mech = theta_e / mp.p
    T_cog = cog_fn(theta_mech)

    domega_m_dt = (T_em - mp.T_load - mp.B * omega_m - T_cog) / mp.J
    dtheta_e_dt = mp.p * omega_m

    P_cu = copper_loss(R, (id_, iq_))
    P_fe = 1e-3 * (omega_e ** 2)
    dT_w_dt = (P_cu + P_fe - (T_w - mp.T_amb) / mp.R_th) / mp.C_th

    return [did_dt, diq_dt, domega_m_dt, dtheta_e_dt, dT_w_dt]

def run_sim(t_end, mp: MotorParams, inv: InverterInputs, cog_fn, fault_hook, x0=None):
    if x0 is None:
        x0 = [0.0, 0.0, 0.0, 0.0, mp.T0]
    sol = solve_ivp(
        fun=lambda t, x: spmsm_dq_ode(t, x, mp, inv, cog_fn, fault_hook),
        t_span=(0.0, t_end),
        y0=x0,
        max_step=1e-4,
        rtol=1e-6,
        atol=1e-8,
        dense_output=False,
    )
    return sol
