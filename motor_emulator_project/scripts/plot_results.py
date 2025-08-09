
import os
import glob
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

RUNS_DIR = os.path.join(os.path.dirname(__file__), "..", "runs")

def plot_series(t, y, title, ylabel, xlabel="Time [s]"):
    plt.figure()
    plt.plot(t, y, label=title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.show()

def plot_file(csv_path):
    df = pd.read_csv(csv_path)
    t = df["t_s"].values
    plot_series(t, df["omega_m_radps"].values, f"Speed: {os.path.basename(csv_path)}", "ω_m [rad/s]")
    plot_series(t, df["torque_Nm"].values, f"Torque: {os.path.basename(csv_path)}", "T_e [N m]")
    plot_series(t, df["T_w_C"].values, f"Winding Temp: {os.path.basename(csv_path)}", "T_w [°C]")

def main():
    files = glob.glob(os.path.join(RUNS_DIR, "*.csv"))
    if not files:
        print("No runs found. Please run: python -m scripts.simulate_all")
        return
    for f in files:
        plot_file(f)

if __name__ == "__main__":
    main()
