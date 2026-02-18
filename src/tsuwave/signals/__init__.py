"""TSU-WAVE Signal Processing Module"""

from .bandpass import ButterworthFilter, TsunamiBandFilter
from .arrival_detect import STALTA, WaveFrontDetector
from .spectral import SpectralAnalyzer, compute_spectrum, find_peak_frequency
from .tidal_remove import TidalRemover, HarmonicAnalysis

__all__ = [
    'ButterworthFilter',
    'TsunamiBandFilter',
    'STALTA',
    'WaveFrontDetector',
    'SpectralAnalyzer',
    'compute_spectrum',
    'find_peak_frequency',
    'TidalRemover',
    'HarmonicAnalysis'
]
