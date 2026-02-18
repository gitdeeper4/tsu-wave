"""CHI Gauge Component"""

import streamlit as st
import plotly.graph_objects as go
from typing import Optional

def display_chi_gauge(chi_value: float, title: str = "Coastal Hazard Index", 
                      zone: Optional[str] = None, height: int = 300):
    """Display CHI gauge chart"""
    
    # Determine status and color
    if chi_value < 0.3:
        status = "LOW"
        color = "green"
    elif chi_value < 0.6:
        status = "MODERATE"
        color = "yellow"
    elif chi_value < 0.8:
        status = "HIGH"
        color = "orange"
    elif chi_value < 1.0:
        status = "SEVERE"
        color = "red"
    else:
        status = "CATASTROPHIC"
        color = "darkred"
    
    # Create gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=chi_value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"{title}<br>{zone if zone else ''}"},
        delta={'reference': 0.6},
        gauge={
            'axis': {'range': [0, 1.2], 'tickwidth': 1},
            'bar': {'color': color},
            'steps': [
                {'range': [0, 0.3], 'color': "lightgreen"},
                {'range': [0.3, 0.6], 'color': "yellow"},
                {'range': [0.6, 0.8], 'color': "orange"},
                {'range': [0.8, 1.0], 'color': "salmon"},
                {'range': [1.0, 1.2], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 0.8
            }
        }
    ))
    
    fig.update_layout(height=height)
    
    # Display in Streamlit
    st.plotly_chart(fig, use_container_width=True)
    
    # Return status for further use
    return status

def get_chi_status(chi_value: float) -> dict:
    """Get status information for CHI value"""
    if chi_value < 0.3:
        return {
            "level": "LOW",
            "color": "green",
            "action": "Monitoring mode",
            "description": "Normal conditions"
        }
    elif chi_value < 0.6:
        return {
            "level": "MODERATE",
            "color": "yellow",
            "action": "Issue advisory",
            "description": "Prepare coastal communities"
        }
    elif chi_value < 0.8:
        return {
            "level": "HIGH",
            "color": "orange",
            "action": "Issue warning",
            "description": "Prepare evacuation"
        }
    elif chi_value < 1.0:
        return {
            "level": "SEVERE",
            "color": "red",
            "action": "Execute evacuation",
            "description": "Evacuate immediately"
        }
    else:
        return {
            "level": "CATASTROPHIC",
            "color": "darkred",
            "action": "Maximum impact",
            "description": "Catastrophic inundation expected"
        }
