"""Butterworth bandpass filter for tsunami signals"""

import numpy as np
from scipy import signal
from typing import Tuple, Optional
import logging

logger = logging.getLogger(__name__)

class ButterworthFilter:
    """Butterworth bandpass filter"""
    
    def __init__(self, order: int = 4):
        self.order = order
        self.sos = None
        self.fs = None
        self.f_low = None
        self.f_high = None
    
    def design(self, fs: float, f_low: float, f_high: float):
        """Design Butterworth bandpass filter
        
        Args:
            fs: sampling frequency [Hz]
            f_low: low cutoff frequency [Hz]
            f_high: high cutoff frequency [Hz]
        """
        self.fs = fs
        self.f_low = f_low
        self.f_high = f_high
        
        # Normalize frequencies
        nyquist = fs / 2
        low = f_low / nyquist
        high = f_high / nyquist
        
        # Design filter
        self.sos = signal.butter(
            self.order, 
            [low, high], 
            btype='band', 
            output='sos'
        )
        
        logger.info(f"Designed {self.order}-order Butterworth filter: "
                   f"{f_low:.1e} - {f_high:.1e} Hz")
    
    def filter(self, data: np.ndarray) -> np.ndarray:
        """Apply filter to data"""
        if self.sos is None:
            raise ValueError("Filter not designed. Call design() first.")
        
        # Apply filter with zero-phase
        filtered = signal.sosfiltfilt(self.sos, data)
        return filtered
    
    def filter_batch(self, data: np.ndarray, chunk_size: int = 10000) -> np.ndarray:
        """Filter large dataset in chunks"""
        if self.sos is None:
            raise ValueError("Filter not designed. Call design() first.")
        
        n_samples = len(data)
        result = np.zeros_like(data)
        
        # Process in chunks
        for i in range(0, n_samples, chunk_size):
            end = min(i + chunk_size, n_samples)
            chunk = data[i:end]
            result[i:end] = signal.sosfiltfilt(self.sos, chunk)
        
        return result
    
    def frequency_response(self, n_points: int = 1000) -> Tuple[np.ndarray, np.ndarray]:
        """Get frequency response"""
        if self.sos is None:
            raise ValueError("Filter not designed")
        
        w, h = signal.sosfreqz(self.sos, worN=n_points)
        return w * self.fs / (2 * np.pi), np.abs(h)

class TsunamiBandFilter(ButterworthFilter):
    """Specialized filter for tsunami frequency band (0.2-5 mHz)"""
    
    def __init__(self, order: int = 4):
        super().__init__(order)
        self.f_low = 0.2e-3  # 0.2 mHz
        self.f_high = 5.0e-3  # 5.0 mHz
    
    def design_for_sampling(self, fs: float):
        """Design filter for given sampling frequency"""
        # Ensure fs is at least twice the high cutoff
        if fs < 2 * self.f_high:
            logger.warning(f"Sampling frequency {fs} Hz may be too low. "
                          f"Minimum required: {2*self.f_high:.2e} Hz")
        
        self.design(fs, self.f_low, self.f_high)
    
    def remove_tidal(self, data: np.ndarray, fs: float) -> np.ndarray:
        """Remove tidal components (below 0.2 mHz)"""
        # Design high-pass filter
        nyquist = fs / 2
        cutoff = 0.2e-3 / nyquist
        
        sos = signal.butter(4, cutoff, btype='high', output='sos')
        filtered = signal.sosfiltfilt(sos, data)
        
        return filtered
    
    def remove_noise(self, data: np.ndarray, fs: float) -> np.ndarray:
        """Remove high-frequency noise (above 5 mHz)"""
        # Design low-pass filter
        nyquist = fs / 2
        cutoff = 5.0e-3 / nyquist
        
        sos = signal.butter(4, cutoff, btype='low', output='sos')
        filtered = signal.sosfiltfilt(sos, data)
        
        return filtered
    
    def process(self, data: np.ndarray, fs: float) -> np.ndarray:
        """Complete processing: bandpass filter"""
        self.design_for_sampling(fs)
        return self.filter(data)
    
    def process_decomposed(self, data: np.ndarray, fs: float) -> dict:
        """Decompose signal into components"""
        # Extract components
        tidal = self.remove_tidal(data, fs)
        tsunami = self.process(data, fs)
        noise = data - tidal - tsunami
        
        return {
            'tidal': tidal,
            'tsunami': tsunami,
            'noise': noise,
            'tsunami_energy': np.sum(tsunami**2),
            'snr': 10 * np.log10(np.sum(tsunami**2) / np.sum(noise**2))
        }
