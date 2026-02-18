"""Alert management system for TSU-WAVE"""

import json
import time
from typing import Dict, List, Optional, Callable
from datetime import datetime, timedelta
from enum import Enum
from pathlib import Path

class AlertLevel(Enum):
    """Alert levels based on CHI thresholds"""
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    SEVERE = "SEVERE"
    CATASTROPHIC = "CATASTROPHIC"

class AlertStatus(Enum):
    """Alert status"""
    PENDING = "pending"
    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"

class Alert:
    """Individual alert instance"""
    
    def __init__(self, 
                 level: AlertLevel,
                 zone: str,
                 chi: float,
                 parameters: Dict,
                 message: str,
                 issued_by: str = "system"):
        
        self.id = f"ALERT-{int(time.time())}-{zone}"
        self.level = level
        self.zone = zone
        self.chi = chi
        self.parameters = parameters
        self.message = message
        self.issued_by = issued_by
        self.issued_at = datetime.utcnow()
        self.expires_at = self.issued_at + timedelta(hours=3)
        self.status = AlertStatus.ACTIVE
        self.acknowledged = False
        self.acknowledged_by = None
        self.acknowledged_at = None
    
    def to_dict(self) -> Dict:
        """Convert alert to dictionary"""
        return {
            'id': self.id,
            'level': self.level.value,
            'zone': self.zone,
            'chi': self.chi,
            'parameters': self.parameters,
            'message': self.message,
            'issued_by': self.issued_by,
            'issued_at': self.issued_at.isoformat(),
            'expires_at': self.expires_at.isoformat(),
            'status': self.status.value,
            'acknowledged': self.acknowledged,
            'acknowledged_by': self.acknowledged_by,
            'acknowledged_at': self.acknowledged_at.isoformat() if self.acknowledged_at else None
        }
    
    def acknowledge(self, user: str):
        """Acknowledge alert"""
        self.acknowledged = True
        self.acknowledged_by = user
        self.acknowledged_at = datetime.utcnow()
    
    def cancel(self):
        """Cancel alert"""
        self.status = AlertStatus.CANCELLED
    
    def is_expired(self) -> bool:
        """Check if alert has expired"""
        return datetime.utcnow() > self.expires_at

class AlertManager:
    """Manages tsunami alerts based on CHI thresholds"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.alerts: Dict[str, Alert] = {}
        self.alert_history: List[Dict] = []
        self.subscribers: List[Callable] = []
        
        # Load configuration
        self.config = self._load_config(config_path)
        
        # Zone registry
        self.zones = self._load_zones()
    
    def _load_config(self, config_path: Optional[str]) -> Dict:
        """Load alert configuration"""
        default_config = {
            'thresholds': {
                'LOW': 0.30,
                'MODERATE': 0.60,
                'HIGH': 0.80,
                'SEVERE': 1.00
            },
            'auto_expiry_hours': 3,
            'require_acknowledgment': ['HIGH', 'SEVERE', 'CATASTROPHIC'],
            'notification_channels': ['dashboard', 'websocket', 'email']
        }
        
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                default_config.update(user_config)
        
        return default_config
    
    def _load_zones(self) -> Dict:
        """Load coastal zone registry"""
        # Pre-defined zones from validation
        return {
            'hilo_bay_hawaii': {
                'name': 'Hilo Bay, Hawaii',
                'becf': 4.8,
                'population': 45000,
                'priority': 'high'
            },
            'miyako_japan': {
                'name': 'Miyako, Japan',
                'becf': 7.3,
                'population': 50000,
                'priority': 'critical'
            },
            'banda_aceh_indonesia': {
                'name': 'Banda Aceh, Indonesia',
                'becf': 7.3,
                'population': 250000,
                'priority': 'critical'
            },
            'khao_lak_thailand': {
                'name': 'Khao Lak, Thailand',
                'becf': 4.1,
                'population': 20000,
                'priority': 'high'
            },
            'crescent_city_california': {
                'name': 'Crescent City, California',
                'becf': 3.7,
                'population': 7000,
                'priority': 'medium'
            }
        }
    
    def get_alert_level(self, chi: float) -> AlertLevel:
        """Determine alert level from CHI value"""
        if chi < self.config['thresholds']['LOW']:
            return AlertLevel.LOW
        elif chi < self.config['thresholds']['MODERATE']:
            return AlertLevel.MODERATE
        elif chi < self.config['thresholds']['HIGH']:
            return AlertLevel.HIGH
        elif chi < self.config['thresholds']['SEVERE']:
            return AlertLevel.SEVERE
        else:
            return AlertLevel.CATASTROPHIC
    
    def get_alert_message(self, level: AlertLevel, zone: str, chi: float) -> str:
        """Generate alert message"""
        messages = {
            AlertLevel.LOW: f"Monitoring mode for {zone} (CHI={chi:.2f})",
            AlertLevel.MODERATE: f"Tsunami advisory for {zone} - prepare coastal communities",
            AlertLevel.HIGH: f"Tsunami WARNING for {zone} - prepare evacuation",
            AlertLevel.SEVERE: f"SEVERE TSUNAMI THREAT for {zone} - EVACUATE IMMEDIATELY",
            AlertLevel.CATASTROPHIC: f"CATASTROPHIC TSUNAMI for {zone} - maximum impact expected"
        }
        return messages.get(level, f"Alert for {zone}")
    
    def create_alert(self, 
                     zone: str,
                     chi: float,
                     parameters: Dict,
                     issued_by: str = "system") -> Optional[Alert]:
        """Create new alert based on CHI value"""
        
        level = self.get_alert_level(chi)
        
        # Don't create alerts for LOW level
        if level == AlertLevel.LOW:
            return None
        
        # Check if active alert already exists for this zone
        for alert in self.alerts.values():
            if (alert.zone == zone and 
                alert.status == AlertStatus.ACTIVE and
                not alert.is_expired()):
                # Update existing alert if level increased
                if self.get_alert_level(alert.chi).value < level.value:
                    alert.status = AlertStatus.EXPIRED
                else:
                    return None
        
        # Create new alert
        message = self.get_alert_message(level, zone, chi)
        alert = Alert(level, zone, chi, parameters, message, issued_by)
        
        self.alerts[alert.id] = alert
        self.alert_history.append(alert.to_dict())
        
        # Notify subscribers
        self._notify_subscribers(alert)
        
        return alert
    
    def get_active_alerts(self) -> List[Dict]:
        """Get all active alerts"""
        active = []
        expired_ids = []
        
        for alert_id, alert in self.alerts.items():
            if alert.status == AlertStatus.ACTIVE:
                if alert.is_expired():
                    alert.status = AlertStatus.EXPIRED
                    expired_ids.append(alert_id)
                else:
                    active.append(alert.to_dict())
        
        # Clean up expired
        for alert_id in expired_ids:
            del self.alerts[alert_id]
        
        return sorted(active, key=lambda x: x['chi'], reverse=True)
    
    def acknowledge_alert(self, alert_id: str, user: str) -> bool:
        """Acknowledge an alert"""
        if alert_id in self.alerts:
            self.alerts[alert_id].acknowledge(user)
            return True
        return False
    
    def cancel_alert(self, alert_id: str) -> bool:
        """Cancel an alert"""
        if alert_id in self.alerts:
            self.alerts[alert_id].cancel()
            return True
        return False
    
    def subscribe(self, callback: Callable):
        """Subscribe to alert notifications"""
        self.subscribers.append(callback)
    
    def _notify_subscribers(self, alert: Alert):
        """Notify all subscribers of new alert"""
        alert_dict = alert.to_dict()
        for callback in self.subscribers:
            try:
                callback(alert_dict)
            except Exception as e:
                print(f"Error notifying subscriber: {e}")
    
    def get_zone_info(self, zone: str) -> Dict:
        """Get information about a coastal zone"""
        if zone in self.zones:
            return self.zones[zone]
        return {
            'name': zone,
            'becf': None,
            'population': None,
            'priority': 'unknown'
        }
    
    def check_thresholds(self, zone: str, chi: float, parameters: Dict) -> Optional[Alert]:
        """Check if thresholds are crossed and create alert if needed"""
        return self.create_alert(zone, chi, parameters)
    
    def get_alert_statistics(self) -> Dict:
        """Get statistics about alerts"""
        total = len(self.alert_history)
        by_level = {}
        
        for alert_dict in self.alert_history:
            level = alert_dict['level']
            by_level[level] = by_level.get(level, 0) + 1
        
        return {
            'total_alerts': total,
            'by_level': by_level,
            'active_count': len(self.get_active_alerts()),
            'zones_monitored': len(self.zones)
        }
