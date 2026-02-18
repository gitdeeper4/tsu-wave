"""TSU-WAVE Hazard Assessment Module

This module implements the Coastal Hazard Index (CHI) and alert management
system, combining the seven physical parameters into actionable warnings.
"""

from .chi import CoastalHazardIndex
from .runup_forecast import RunupForecast
from .alert_manager import AlertManager
from .inundation_map import InundationMapper

__all__ = [
    'CoastalHazardIndex',
    'RunupForecast',
    'AlertManager',
    'InundationMapper'
]
