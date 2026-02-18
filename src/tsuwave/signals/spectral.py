"""Spectral analysis for tsunami signals"""

import numpy as np
from scipy import signal, fft
from typing import Tuple, Optional, Dict
import logging

logger = logging.getLogger(__name__)

class SpectralAnalyzer:
    """Spectral analysis for tsunami signals"""
    
    def __init__(self, fs: float = 1.0/60):  # 1 minute default
        self.fs = fs
        self.nperseg = 2048
        self.noverlap = 1024
    
    def compute_psd(self, data: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Compute power spectral density using Welch's method"""
        freqs, psd = signal.welch(
            data,
            fs=self.fs,
            nperseg=min(self.nperseg, len(data)//4),
            noverlap=min(self.noverlap, len(data)//8),
            scaling='density'
        )
        return freqs, psd
    
    def find_peak_frequency(self, freqs: np.ndarray, psd: np.ndarray,
                             f_min: float = 0.2e-3, f_max: float = 5.0e-3) -> dict:
        """Find peak frequency in tsunami band"""
        # Mask tsunami band
        mask = (freqs >= f_min) & (freqs <= f_max)
        
        if not np.any(mask):
            return {
                'f_peak': None,
                'e_peak': None,
                'band_energy': 0
            }
        
        band_freqs = freqs[mask]
        band_psd = psd[mask]
        
        # Find peak
        peak_idx = np.argmax(band_psd)
        f_peak = band_freqs[peak_idx]
        e_peak = band_psd[peak_idx]
        
        # Total energy in band
        df = np.mean(np.diff(freqs))
        band_energy = np.sum(band_psd) * df
        
        return {
            'f_peak_hz': float(f_peak),
            'f_peak_mhz': float(f_peak * 1000),
            'period_min': float(1 / (f_peak * 60)),
            'e_peak': float(e_peak),
            'band_energy': float(band_energy)
        }
    
    def compute_bandwidth(self, freqs: np.ndarray, psd: np.ndarray,
                           f_peak: float, threshold: float = 0.95) -> dict:
        """Compute spectral bandwidth containing threshold% energy"""
        # Find indices around peak
        peak_idx = np.argmin(np.abs(freqs - f_peak))
        
        # Cumulative energy
        total_energy = np.sum(psd)
        cumsum = np.cumsum(psd) / total_energy
        
        # Find frequencies at threshold
        f_low_idx = np.where(cumsum >= (1 - threshold)/2)[0]
        f_high_idx = np.where(cumsum >= (1 + threshold)/2)[0]
        
        if len(f_low_idx) > 0 and len(f_high_idx) > 0:
            f_low = freqs[f_low_idx[0]]
            f_high = freqs[f_high_idx[0]]
            bandwidth = f_high - f_low
            sdb = bandwidth / f_peak
        else:
            bandwidth = np.nan
            sdb = np.nan
        
        return {
            'f_low_hz': float(f_low) if not np.isnan(f_low) else None,
            'f_high_hz': float(f_high) if not np.isnan(f_high) else None,
            'bandwidth_hz': float(bandwidth) if not np.isnan(bandwidth) else None,
            'sdb': float(sdb) if not np.isnan(sdb) else None
        }
    
    def compute_harmonics(self, freqs: np.ndarray, psd: np.ndarray,
                           f_fundamental: float, n_harmonics: int = 4) -> Dict:
        """Compute energy in harmonics"""
        harmonics = {}
        
        for i in range(1, n_harmonics + 1):
            f_harm = i * f_fundamental
            idx = np.argmin(np.abs(freqs - f_harm))
            if idx < len(psd):
                harmonics[f'H{i}'] = float(psd[idx])
        
        # Normalize
        total = sum(harmonics.values())
        if total > 0:
            for k in harmonics:
                harmonics[k] /= total
        
        # Check for nonlinear transfer (F₂ > 15%)
        f2 = harmonics.get('H2', 0)
        harmonics['nonlinear_transfer'] = f2 > 0.15
        
        return harmonics
    
    def analyze(self, data: np.ndarray) -> Dict:
        """Complete spectral analysis"""
        # Compute PSD
        freqs, psd = self.compute_psd(data)
        
        # Find peak
        peak_info = self.find_peak_frequency(freqs, psd)
        
        if peak_info['f_peak_hz'] is None:
            return {'error': 'No significant peak found'}
        
        # Compute bandwidth
        bandwidth_info = self.compute_bandwidth(
            freqs, psd, peak_info['f_peak_hz']
        )
        
        # Compute harmonics
        harmonics = self.compute_harmonics(
            freqs, psd, peak_info['f_peak_hz']
        )
        
        return {
            'peak': peak_info,
            'bandwidth': bandwidth_info,
            'harmonics': harmonics,
            'sdb': bandwidth_info['sdb'],
            'threat_level': self.get_threat_level(bandwidth_info['sdb'])
        }
    
    def get_threat_level(self, sdb: Optional[float]) -> str:
        """Get threat level from SDB"""
        if sdb is None:
            return "UNKNOWN"
        elif sdb < 1.0:
            return "CRITICAL - Narrow-band coherent bore"
        elif sdb < 2.5:
            return "HIGH - Moderate bandwidth"
        elif sdb < 3.5:
            return "MODERATE - Broad bandwidth"
        else:
            return "LOW - Broad dispersed packet"
    
    def spectrogram(self, data: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Compute spectrogram for visualization"""
        f, t, Sxx = signal.spectrogram(
            data,
            fs=self.fs,
            nperseg=self.nperseg,
            noverlap=self.noverlap
        )
        return f, t, 10 * np.log10(Sxx + 1e-10)

# Utility functions
def compute_spectrum(data: np.ndarray, fs: float) -> Tuple[np.ndarray, np.ndarray]:
    """Simple FFT-based spectrum"""
    n = len(data)
    fft_vals = fft.fft(data)
    fft_vals = fft_vals[:n//2]
    
    psd = np.abs(fft_vals)**2 / (fs * n)
    psd[1:-1] *= 2
    
    freqs = fft.fftfreq(n, 1/fs)[:n//2]
    
    return freqs, psd

def find_peak_frequency(freqs: np.ndarray, psd: np.ndarray,
                         f_min: float = 0.2e-3, f_max: float = 5.0e-3) -> float:
    """Find peak frequency in band"""
    mask = (freqs >= f_min) & (freqs <= f_max)
    band_freqs = freqs[mask]
    band_psd = psd[mask]
    
    if len(band_psd) == 0:
        return np.nan
    
    return band_freqs[np.argmax(band_psd)]
