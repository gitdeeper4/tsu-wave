"""BECF Map Viewer Component"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, List, Optional

# Pre-computed BECF values for global bays
BECF_DATABASE = {
    "pacific": {
        "Hilo Bay, Hawaii": 4.8,
        "Miyako, Japan": 7.3,
        "Crescent City, California": 3.7,
        "Monai Valley, Okushiri, JP": 12.3,
        "Onagawa, Miyagi, Japan": 5.8,
        "Khao Lak, Thailand": 4.1,
        "Guam, Tumon Bay": 3.9,
        "Pago Pago Harbour, Samoa": 4.6,
        "Lyttelton Harbour, NZ": 3.2,
        "Cook Inlet Head, Alaska": 5.1
    },
    "indian": {
        "Banda Aceh, NW Sumatra": 7.3,
        "Galle Harbour, Sri Lanka": 3.1,
        "Lamu Archipelago, Kenya": 2.8
    },
    "atlantic": {
        "Gulf of Corinth, Greece": 3.3,
        "Messina Strait, Italy": 4.7,
        "Cadiz Bay, Spain": 2.9
    }
}

def view_becf_map(region: str = "all"):
    """Display BECF map for selected region"""
    
    st.header("Bathymetric Energy Concentration Factor (BECF)")
    st.markdown("""
    BECF quantifies energy amplification by convergent bathymetric geometries.
    Values > 4.0 indicate strong focusing and increased tsunami hazard.
    """)
    
    # Region selector
    region = st.selectbox(
        "Select Region",
        ["all", "pacific", "indian", "atlantic"],
        index=0
    )
    
    # Prepare data
    data = []
    if region == "all":
        for reg, zones in BECF_DATABASE.items():
            for zone, becf in zones.items():
                data.append({"Zone": zone, "BECF": becf, "Region": reg.capitalize()})
    else:
        for zone, becf in BECF_DATABASE.get(region, {}).items():
            data.append({"Zone": zone, "BECF": becf, "Region": region.capitalize()})
    
    df = pd.DataFrame(data)
    df = df.sort_values("BECF", ascending=False)
    
    # Display bar chart
    fig = px.bar(
        df,
        x="Zone",
        y="BECF",
        color="Region" if region == "all" else None,
        title=f"BECF Values - {region.capitalize() if region != 'all' else 'Global'}",
        labels={"BECF": "BECF Value"},
        color_continuous_scale="Viridis"
    )
    
    # Add threshold lines
    fig.add_hline(y=2.0, line_dash="dash", line_color="green", 
                  annotation_text="SAFE", annotation_position="bottom right")
    fig.add_hline(y=4.0, line_dash="dash", line_color="orange", 
                  annotation_text="ALERT", annotation_position="bottom right")
    fig.add_hline(y=6.0, line_dash="dash", line_color="red", 
                  annotation_text="CRITICAL", annotation_position="bottom right")
    
    fig.update_layout(
        xaxis_tickangle=-45,
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Display data table
    st.subheader("BECF Values by Zone")
    
    # Color coding
    def color_becf(val):
        if val < 2.0:
            return 'background-color: lightgreen'
        elif val < 4.0:
            return 'background-color: yellow'
        elif val < 6.0:
            return 'background-color: orange'
        else:
            return 'background-color: lightcoral'
    
    styled_df = df.style.applymap(color_becf, subset=['BECF'])
    st.dataframe(styled_df, use_container_width=True)
    
    # Statistics
    st.subheader("Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Number of Zones", len(df))
    with col2:
        st.metric("Mean BECF", f"{df['BECF'].mean():.2f}")
    with col3:
        st.metric("Max BECF", f"{df['BECF'].max():.2f}")
    with col4:
        st.metric("Min BECF", f"{df['BECF'].min():.2f}")
    
    # Zone selector for detailed view
    st.subheader("Zone Details")
    selected_zone = st.selectbox("Select Zone for Details", df["Zone"].tolist())
    
    if selected_zone:
        zone_data = df[df["Zone"] == selected_zone].iloc[0]
        
        st.markdown(f"""
        ### {selected_zone}
        
        **BECF Value:** {zone_data['BECF']:.2f}
        
        **Hazard Level:**
        """)
        
        if zone_data['BECF'] < 2.0:
            st.success("✅ SAFE - No focusing")
        elif zone_data['BECF'] < 4.0:
            st.info("ℹ️ MONITOR - Moderate focusing")
        elif zone_data['BECF'] < 6.0:
            st.warning("⚠️ ALERT - Strong focusing")
        else:
            st.error("🚨 CRITICAL - Extreme focusing")

def get_becf_for_zone(zone_name: str) -> Optional[float]:
    """Get BECF value for specific zone"""
    for region in BECF_DATABASE.values():
        if zone_name in region:
            return region[zone_name]
    return None

def display_becf_legend():
    """Display BECF legend"""
    st.markdown("""
    ### BECF Legend
    
    | Range | Status | Description |
    |-------|--------|-------------|
    | < 2.0 | 🟢 SAFE | No focusing |
    | 2.0 - 4.0 | 🟡 MONITOR | Moderate focusing |
    | 4.0 - 6.0 | 🟠 ALERT | Strong focusing |
    | > 6.0 | 🔴 CRITICAL | Extreme focusing |
    
    **Interpretation:**
    - BECF multiplies wave energy at shoreline
    - Run-up ≈ √BECF × deep ocean height
    - Critical zones require immediate evacuation planning
    """)

def compute_becf_interactive():
    """Interactive BECF calculator"""
    
    st.subheader("Interactive BECF Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        H0 = st.number_input("Deep Ocean Depth (m)", value=6000.0, step=100.0)
        H = st.number_input("Local Depth (m)", value=200.0, step=10.0)
    
    with col2:
        b0 = st.number_input("Initial Ray Width (km)", value=100.0, step=5.0)
        b = st.number_input("Local Ray Width (km)", value=25.0, step=5.0)
    
    if st.button("Compute BECF"):
        # Green's Law amplification
        greens = (H0 / H) ** 0.5
        
        # Ray tube convergence
        convergence = b0 / b
        
        # BECF
        becf = greens * convergence
        
        st.success(f"**BECF = {becf:.2f}**")
        st.markdown(f"""
        - Green's Law factor: {greens:.2f}
        - Ray convergence: {convergence:.2f}
        - Estimated run-up amplification: {np.sqrt(becf):.2f}x
        """)
        
        # Status
        if becf < 2.0:
            st.success("✅ SAFE")
        elif becf < 4.0:
            st.info("ℹ️ MONITOR")
        elif becf < 6.0:
            st.warning("⚠️ ALERT")
        else:
            st.error("🚨 CRITICAL")
