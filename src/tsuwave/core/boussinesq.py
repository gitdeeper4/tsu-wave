"""Boussinesq dispersion corrections for tsunami modeling"""

import numpy as np

class BoussinesqCorrection:
    """Boussinesq-type dispersion terms for NSWE"""
    
    def __init__(self):
        self.g = 9.81
    
    @staticmethod
    def compute_bo(H, eta, wavelength):
        """Compute Boussinesq parameter Bo = H³/(η·λ²)
        
        Bo >> 1: Dispersion dominates (stable)
        Bo ~ 1:  Transitional
        Bo << 1: Nonlinearity dominates (unstable)
        """
        return H**3 / (eta * wavelength**2)
    
    @staticmethod
    def compute_hfsi(H, eta, wavelength):
        """Compute Hydrodynamic Front Stability Index HFSI = tanh(Bo)
        
        HFSI > 0.80: Highly stable
        HFSI 0.60-0.80: Weakly unstable (MONITOR)
        HFSI 0.40-0.60: Strongly unstable (ALERT)
        HFSI < 0.40: Breaking imminent (CRITICAL)
        """
        Bo = BoussinesqCorrection.compute_bo(H, eta, wavelength)
        return np.tanh(Bo)
    
    @staticmethod
    def nonlinear_celerity_correction(H, eta, wavelength, c0):
        """Compute nonlinear celerity correction
        
        c_NL = c₀·[1 + 3η/4H − π²H²/6λ²]
        """
        correction = 1 + (3*eta)/(4*H) - (np.pi**2 * H**2)/(6 * wavelength**2)
        return c0 * correction
    
    def dispersion_term(self, u, H, dx):
        """Compute Boussinesq dispersion term (H²/3)·∂³u/∂x³"""
        # Third derivative approximation
        d3u = np.gradient(np.gradient(np.gradient(u, dx), dx), dx)
        return (H**2 / 3) * d3u
    
    def enhanced_momentum(self, u, H, eta, dx):
        """Enhanced momentum equation with Boussinesq term"""
        # Standard momentum tendency
        du_dt_std = -u * np.gradient(u, dx) - self.g * np.gradient(eta, dx)
        
        # Boussinesq dispersion correction
        du_dt_disp = self.dispersion_term(u, H, dx)
        
        return du_dt_std + du_dt_disp
