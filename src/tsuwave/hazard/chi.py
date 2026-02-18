"""Coastal Hazard Index (CHI)

Combines all seven parameters into a single actionable index.

CHI = Σ w_i · P_i*

Parameter weights (from 23-event sensitivity analysis):
    w_WCC  = 0.12   w_KPR  = 0.19   w_HFSI = 0.24
    w_BECF = 0.21   w_SDB  = 0.08   w_SBSP = 0.11
    w_SMVI = 0.05   Σw = 1.00
"""

import numpy as np
from typing import Dict, List, Optional
from datetime import datetime

class CoastalHazardIndex:
    """
    Coastal Hazard Index - Multi-parameter hazard assessment
    
    CHI < 0.30:  LOW - Monitoring mode
    CHI 0.30-0.60: MODERATE - Issue advisory
    CHI 0.60-0.80: HIGH - Issue warning / prepare evacuation
    CHI 0.80-1.00: SEVERE - Execute evacuation
    CHI > 1.00: CATASTROPHIC - Maximum impact expected
    """
    
    def __init__(self):
        # Parameter weights from validation
        self.weights = {
            'wcc': 0.12,
            'kpr': 0.19,
            'hfsi': 0.24,
            'becf': 0.21,
            'sdb': 0.08,
            'sbsp': 0.11,
            'smvi': 0.05
        }
        
        # Critical thresholds for normalization
        self.critical_thresholds = {
            'wcc': 1.58,
            'kpr': 2.0,
            'hfsi': 0.4,
            'becf': 6.0,
            'sdb': 1.0,
            'sbsp': 1.2,
            'smvi': 0.6
        }
        
        # Safe thresholds for normalization
        self.safe_thresholds = {
            'wcc': 1.0,
            'kpr': 1.0,
            'hfsi': 1.0,
            'becf': 1.0,
            'sdb': 3.5,
            'sbsp': 0.0,
            'smvi': 0.0
        }
        
        # CHI thresholds
        self.chi_thresholds = {
            'low': 0.30,
            'moderate': 0.60,
            'high': 0.80,
            'severe': 1.00
        }
    
    def normalize_parameter(self, param_name: str, value: float) -> float:
        """Normalize parameter to [0,1] scale based on thresholds
        
        P_i* = (P_i - P_i,min) / (P_i,crit - P_i,min)
        """
        safe = self.safe_thresholds.get(param_name, 0)
        critical = self.critical_thresholds.get(param_name, 1)
        
        # Special handling for parameters where lower is worse
        if param_name in ['hfsi', 'sdb']:
            # For HFSI and SDB, lower values are more dangerous
            if value <= critical:
                return 1.0
            elif value >= safe:
                return 0.0
            else:
                return (safe - value) / (safe - critical)
        else:
            # For other parameters, higher values are more dangerous
            if value >= critical:
                return 1.0
            elif value <= safe:
                return 0.0
            else:
                return (value - safe) / (critical - safe)
    
    def compute_chi(self, parameters: Dict[str, float]) -> Dict:
        """Compute Coastal Hazard Index from seven parameters
        
        Args:
            parameters: dict with parameter values
                       {'wcc': 1.31, 'kpr': 1.44, ...}
        
        Returns:
            dict with CHI value, status, and component contributions
        """
        normalized = {}
        contributions = {}
        
        # Normalize each parameter
        for param, value in parameters.items():
            if param in self.weights:
                norm = self.normalize_parameter(param, value)
                normalized[param] = norm
                contributions[param] = norm * self.weights[param]
        
        # Compute weighted sum
        chi = sum(contributions.values())
        
        # Clip to reasonable range
        chi = np.clip(chi, 0, 1.2)
        
        return {
            'value': float(chi),
            'status': self.get_status(chi),
            'normalized': normalized,
            'contributions': contributions,
            'weights': self.weights,
            'timestamp': datetime.utcnow().isoformat()
        }
    
    def get_status(self, chi: float) -> str:
        """Get alert status based on CHI value"""
        if chi < self.chi_thresholds['low']:
            return 'LOW'
        elif chi < self.chi_thresholds['moderate']:
            return 'MODERATE'
        elif chi < self.chi_thresholds['high']:
            return 'HIGH'
        elif chi < self.chi_thresholds['severe']:
            return 'SEVERE'
        else:
            return 'CATASTROPHIC'
    
    def get_action(self, chi: float) -> str:
        """Get recommended action based on CHI value"""
        if chi < 0.30:
            return "Monitoring mode - continue observation"
        elif chi < 0.60:
            return "Issue advisory - prepare coastal communities"
        elif chi < 0.80:
            return "Issue warning - prepare evacuation"
        elif chi < 1.00:
            return "Execute evacuation immediately"
        else:
            return "CATASTROPHIC - maximum impact expected"
    
    def estimate_runup(self, chi: float, reference_runup: float = 1.0) -> float:
        """Estimate run-up from CHI using validated scaling
        
        R_predicted = R_ref · exp(2.3 · CHI)
        
        Args:
            chi: Coastal Hazard Index
            reference_runup: reference run-up height [m]
        
        Returns:
            estimated_runup: predicted run-up height [m]
        """
        return reference_runup * np.exp(2.3 * chi)
    
    def analyze_contributions(self, parameters: Dict[str, float]) -> Dict:
        """Analyze which parameters contribute most to hazard"""
        chi_result = self.compute_chi(parameters)
        
        # Sort contributions
        contributions = chi_result['contributions']
        sorted_contrib = sorted(
            contributions.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        # Calculate percentage contributions
        total = chi_result['value']
        percentages = {
            param: (contrib / total * 100) if total > 0 else 0
            for param, contrib in contributions.items()
        }
        
        return {
            'chi': chi_result,
            'primary_driver': sorted_contrib[0][0] if sorted_contrib else None,
            'contributions_sorted': sorted_contrib,
            'percentages': percentages,
            'dominant_factor': max(percentages, key=percentages.get)
        }
    
    def validate_event(self, parameters: Dict, observed_runup: float):
        """Validate CHI against observed run-up"""
        chi_result = self.compute_chi(parameters)
        predicted_runup = self.estimate_runup(chi_result['value'])
        
        error = abs(predicted_runup - observed_runup) / observed_runup * 100
        
        validation = {
            'chi': chi_result,
            'predicted_runup': float(predicted_runup),
            'observed_runup': observed_runup,
            'error_percent': float(error),
            'within_15_percent': error < 15
        }
        
        return validation
