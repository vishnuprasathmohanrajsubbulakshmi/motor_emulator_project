
import numpy as np

def single_harmonic(amplitude=0.05, order=12):
    def _cog(theta_mech):
        return amplitude * np.sin(order * theta_mech)
    return _cog

def harmonic_series(amps=(0.05, 0.02), orders=(12, 24)):
    def _cog(theta_mech):
        s = 0.0
        for a, n in zip(amps, orders):
            s += a * np.sin(n * theta_mech)
        return s
    return _cog
