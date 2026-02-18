"""Vorticity transport calculations for SMVI (Sub-Surface Micro-Vorticity Index)"""

import numpy as np
from scipy import ndimage

class VorticityTransport:
    """2D vorticity transport for SMVI computation"""
    
    def __init__(self):
        self.nu_h = 1.0  # Horizontal eddy viscosity
    
    @staticmethod
    def compute_vorticity(u, v, dx, dy):
        """Compute vertical vorticity ζ = ∂v/∂x - ∂u/∂y
        
        Args:
            u, v: 2D velocity components [m/s]
            dx, dy: grid spacing [m]
        
        Returns:
            ζ: vorticity field [s⁻¹]
        """
        dv_dx = np.gradient(v, dx, axis=1)
        du_dy = np.gradient(u, dy, axis=0)
        return dv_dx - du_dy
    
    def compute_smvi(self, vorticity, bathymetry_slope, reference=0.01):
        """Compute Sub-Surface Micro-Vorticity Index
        
        SMVI = (1/A)·∫∫|ζ|dA / ζ_reference
        
        SMVI < 0.20: Coherent planar front (SAFE)
        SMVI 0.20-0.40: Weak distortion (MONITOR)
        SMVI 0.40-0.60: Moderate fragmentation (ALERT)
        SMVI > 0.60: Coherence breakdown (CRITICAL)
        
        Args:
            vorticity: 2D vorticity field [s⁻¹]
            bathymetry_slope: bathymetric slope |∇H|
            reference: reference vorticity scale
        
        Returns:
            smvi: Sub-Surface Micro-Vorticity Index
        """
        mean_abs_vorticity = np.mean(np.abs(vorticity))
        smvi = mean_abs_vorticity / (reference * bathymetry_slope + 1e-10)
        return np.clip(smvi, 0, 1)
    
    @staticmethod
    def bathymetry_gradient(H, dx, dy):
        """Compute bathymetric slope gradients |∇H|
        
        Args:
            H: bathymetry array [m]
            dx, dy: grid spacing [m]
        
        Returns:
            slope: 2D array of slope magnitudes
        """
        dH_dx = np.gradient(H, dx, axis=1)
        dH_dy = np.gradient(H, dy, axis=0)
        return np.sqrt(dH_dx**2 + dH_dy**2)
    
    def vorticity_transport(self, zeta, u, v, dx, dy, dt):
        """Compute vorticity transport
        
        ∂ζ/∂t + u·∂ζ/∂x + v·∂ζ/∂y = ζ·∇·u + ν_H·∇²ζ
        """
        # Advection terms
        dzeta_dx = np.gradient(zeta, dx, axis=1)
        dzeta_dy = np.gradient(zeta, dy, axis=0)
        advection = u * dzeta_dx + v * dzeta_dy
        
        # Divergence term
        du_dx = np.gradient(u, dx, axis=1)
        dv_dy = np.gradient(v, dy, axis=0)
        divergence = zeta * (du_dx + dv_dy)
        
        # Diffusion term
        laplacian = ndimage.laplace(zeta) / (dx*dy)
        diffusion = self.nu_h * laplacian
        
        # Time evolution
        dzeta_dt = -advection + divergence + diffusion
        zeta_new = zeta + dt * dzeta_dt
        
        return zeta_new
    
    @staticmethod
    def vortex_strength(zeta, threshold=0.01):
        """Identify and measure vortex structures"""
        # Find regions with high vorticity
        vortex_mask = np.abs(zeta) > threshold
        
        # Label connected components
        labeled, num_vortices = ndimage.label(vortex_mask)
        
        # Measure properties of each vortex
        vortex_props = []
        for i in range(1, num_vortices + 1):
            mask = labeled == i
            area = np.sum(mask)
            mean_zeta = np.mean(zeta[mask])
            max_zeta = np.max(np.abs(zeta[mask]))
            
            vortex_props.append({
                'id': i,
                'area': area,
                'mean_vorticity': mean_zeta,
                'max_vorticity': max_zeta
            })
        
        return vortex_props, num_vortices
