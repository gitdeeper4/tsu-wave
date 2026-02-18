"""Inundation mapping for tsunami flooding"""

import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from pathlib import Path
import json

@dataclass
class InundationPoint:
    """Point in inundation map"""
    x: float
    y: float
    elevation: float
    inundation_depth: float
    flow_velocity: float
    arrival_time: float

class InundationMapper:
    """
    Generate inundation maps from run-up forecasts and topography
    
    Based on validated run-up scaling and simplified inundation models.
    """
    
    def __init__(self, resolution: float = 10.0):  # 10m resolution
        self.resolution = resolution
        self.g = 9.81
    
    def load_dem(self, zone: str) -> Optional[np.ndarray]:
        """Load digital elevation model for zone"""
        # Try to load from data directory
        dem_path = Path(__file__).parent.parent.parent / 'data' / 'bathymetry' / f'{zone}_dem.npy'
        
        if dem_path.exists():
            return np.load(dem_path)
        else:
            # Return synthetic DEM for testing
            return self._create_synthetic_dem()
    
    def _create_synthetic_dem(self, size: int = 100) -> np.ndarray:
        """Create synthetic DEM for testing"""
        x = np.linspace(-5000, 5000, size)
        y = np.linspace(-5000, 5000, size)
        X, Y = np.meshgrid(x, y)
        
        # Simple beach profile
        distance_from_shore = np.abs(X)
        elevation = 5 * np.exp(-distance_from_shore / 1000) - 10
        elevation = np.maximum(elevation, -50)  # ocean depth max 50m
        
        return elevation
    
    def compute_inundation(self, 
                          zone: str,
                          runup_height: float,
                          shoreline_position: Tuple[float, float] = (0, 0)) -> Dict:
        """Compute inundation map for a zone
        
        Args:
            zone: coastal zone name
            runup_height: forecast run-up height [m]
            shoreline_position: (x, y) coordinates of shoreline
        
        Returns:
            dict with inundation map data
        """
        # Load DEM
        dem = self.load_dem(zone)
        if dem is None:
            dem = self._create_synthetic_dem()
        
        ny, nx = dem.shape
        
        # Create coordinate grids
        x = np.linspace(-5000, 5000, nx)
        y = np.linspace(-5000, 5000, ny)
        X, Y = np.meshgrid(x, y)
        
        # Distance from shoreline
        distance = np.sqrt((X - shoreline_position[0])**2 + 
                          (Y - shoreline_position[1])**2)
        
        # Simple inundation model
        # Water depth decreases linearly with distance from shore
        max_inundation_distance = runup_height / 0.01  # assume 1% slope
        
        inundation_depth = np.zeros_like(dem)
        mask = distance < max_inundation_distance
        inundation_depth[mask] = runup_height * (1 - distance[mask] / max_inundation_distance)
        
        # Only flood areas below runup height
        flood_mask = (inundation_depth > 0) & (dem < runup_height)
        inundation_depth = inundation_depth * flood_mask
        
        # Simple flow velocity model
        flow_velocity = np.sqrt(2 * self.g * inundation_depth)
        
        # Arrival time (simplified)
        wave_speed = np.sqrt(self.g * 10)  # assume 10m depth average
        arrival_time = distance / wave_speed
        
        # Extract inundation points
        points = []
        for i in range(0, ny, 10):  # sample every 10th point
            for j in range(0, nx, 10):
                if flood_mask[i, j]:
                    points.append(InundationPoint(
                        x=float(X[i, j]),
                        y=float(Y[i, j]),
                        elevation=float(dem[i, j]),
                        inundation_depth=float(inundation_depth[i, j]),
                        flow_velocity=float(flow_velocity[i, j]),
                        arrival_time=float(arrival_time[i, j])
                    ))
        
        # Calculate statistics
        total_flooded_area = np.sum(flood_mask) * self.resolution**2
        
        return {
            'zone': zone,
            'runup_height': runup_height,
            'grid': {
                'nx': nx,
                'ny': ny,
                'x_min': float(x[0]),
                'x_max': float(x[-1]),
                'y_min': float(y[0]),
                'y_max': float(y[-1]),
                'resolution': self.resolution
            },
            'inundation': {
                'depth_map': inundation_depth.tolist(),
                'velocity_map': flow_velocity.tolist(),
                'arrival_map': arrival_time.tolist(),
                'flood_mask': flood_mask.tolist()
            },
            'statistics': {
                'max_depth': float(np.max(inundation_depth)),
                'mean_depth': float(np.mean(inundation_depth[flood_mask])),
                'total_flooded_area_km2': float(total_flooded_area / 1e6),
                'max_inundation_distance_km': float(max_inundation_distance / 1000),
                'estimated_affected_population': self._estimate_population(zone, flood_mask)
            },
            'points': [{
                'x': p.x,
                'y': p.y,
                'elevation': p.elevation,
                'depth': p.inundation_depth,
                'velocity': p.flow_velocity,
                'arrival_time_min': p.arrival_time / 60
            } for p in points[:100]]  # limit to 100 points
        }
    
    def _estimate_population(self, zone: str, flood_mask: np.ndarray) -> int:
        """Estimate population affected by inundation"""
        # Population density by zone (simplified)
        densities = {
            'hilo_bay_hawaii': 500,  # people per km²
            'miyako_japan': 1000,
            'banda_aceh_indonesia': 2000,
            'khao_lak_thailand': 300,
            'crescent_city_california': 400
        }
        
        density = densities.get(zone, 100)
        flooded_area_km2 = np.sum(flood_mask) * self.resolution**2 / 1e6
        
        return int(flooded_area_km2 * density)
    
    def get_evacuation_zones(self, 
                            zone: str,
                            runup_height: float,
                            safety_factor: float = 1.5) -> Dict:
        """Generate evacuation zones based on inundation
        
        Args:
            zone: coastal zone name
            runup_height: forecast run-up [m]
            safety_factor: multiplier for conservative evacuation
        
        Returns:
            dict with evacuation zones
        """
        # Compute base inundation
        inundation = self.compute_inundation(zone, runup_height)
        
        # Conservative evacuation (higher run-up)
        evacuation = self.compute_inundation(zone, runup_height * safety_factor)
        
        return {
            'zone': zone,
            'runup_height': runup_height,
            'safety_factor': safety_factor,
            'warning_zone': inundation['flood_mask'],
            'evacuation_zone': evacuation['flood_mask'],
            'estimated_affected_population': inundation['statistics']['estimated_affected_population'],
            'estimated_evacuation_population': evacuation['statistics']['estimated_affected_population'],
            'evacuation_radius_km': inundation['statistics']['max_inundation_distance_km'] * safety_factor
        }
    
    def export_geojson(self, zone: str, runup_height: float, output_path: str):
        """Export inundation map as GeoJSON"""
        inundation = self.compute_inundation(zone, runup_height)
        
        # Create GeoJSON structure
        geojson = {
            'type': 'FeatureCollection',
            'features': []
        }
        
        # Add inundation polygon
        # (simplified - would need actual polygon generation)
        
        with open(output_path, 'w') as f:
            json.dump(geojson, f, indent=2)
        
        return output_path
