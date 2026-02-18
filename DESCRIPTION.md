# TSU-WAVE: Technical Project Description

## 1. General Definition
**TSU-WAVE** (Tsunami Spectral Understanding of Wave-Amplitude Variance and Energy) is a comprehensive physics-based framework for real-time analysis of tsunami wave front evolution, energy transfer dynamics, and coastal inundation forecasting.

## 2. Scientific Problem
Current tsunami warning systems rely primarily on seismic detection and linear propagation models, resulting in run-up prediction errors of 40–300%. No operational system integrates nonlinear wave front evolution, bathymetric energy focusing, hydrodynamic stability analysis, spectral energy decomposition, and micro-vorticity effects in real time.

## 3. Proposed Solution
Development of an integrated platform that performs continuous multi-parameter assessment of seven critical hydrodynamic indicators:

### 3.1 Seven-Parameter Hydrodynamic Framework

| Parameter | Name | Physical Meaning |
|-----------|------|------------------|
| **WCC** | Wave Front Celerity Coefficient | Measures departure from linear propagation speed |
| **KPR** | Kinetic-to-Potential Energy Transfer Ratio | Tracks energy partition and bore formation |
| **HFSI** | Hydrodynamic Front Stability Index | Quantifies wave front stability via Boussinesq parameter |
| **BECF** | Bathymetric Energy Concentration Factor | Energy amplification by convergent bathymetry |
| **SDB** | Spectral Dispersion Bandwidth | Tracks spectral spreading and harmonic transfer |
| **SBSP** | Shoreline Boundary Stress Parameter | Estimates inundation momentum flux |
| **SMVI** | Sub-Surface Micro-Vorticity Index | Detects vorticity at bathymetric slope breaks |

### 3.2 Governing Equations

**Nonlinear Shallow-Water Equations (NSWE):**
```

∂η/∂t + ∂[(H+η)u]/∂x + ∂[(H+η)v]/∂y = 0
∂u/∂t + u·∂u/∂x + v·∂u/∂y + g·∂η/∂x = −τ_bx/[ρ·(H+η)]
∂v/∂t + u·∂v/∂x + v·∂v/∂y + g·∂η/∂y = −τ_by/[ρ·(H+η)]

```

**Coastal Hazard Index (CHI):**
```

CHI = 0.12·WCC* + 0.19·KPR* + 0.24·HFSI* + 0.21·BECF* + 0.08·SDB* + 0.11·SBSP* + 0.05·SMVI*

```

## 4. Methodology
- Real-time data ingestion from DART buoys, tide gauges, and ADCP arrays
- Signal processing (Butterworth filtering, STA/LTA detection, FFT spectral analysis)
- NSWE numerical integration (Fortran 90 core with Python wrapper)
- Seven-parameter computation at sampling rates from 15 seconds to 5 minutes
- CHI aggregation with empirically-determined weights (23-event validation)
- Threshold-based alert generation with 67-minute mean lead time

## 5. Applications

| Application | Description |
|-------------|-------------|
| **Tsunami Warning Centers** | Real-time operational decision support |
| **Coastal Management** | Evacuation planning and zone mapping |
| **Research** | Hydrodynamic analysis of historical events |
| **Education** | Physics-based tsunami dynamics teaching |
| **Infrastructure Planning** | Siting of vertical evacuation structures |

## 6. Validation
- **23 documented events** (1990–2026)
- **Propagation distances**: 180 km – 14,200 km
- **Run-up heights**: 0.3 m – 40.5 m
- **Data sources**: 847 tide gauge records · 134 DART records · 712 run-up surveys

## 7. Key Physical Findings

| Finding | Value |
|---------|-------|
| Instability onset threshold | h/H₀ = 0.42 ± 0.05 |
| Bottom friction exponent (field) | β = 0.73 ± 0.04 |
| BECF–run-up correlation | ρ = +0.947 (p < 0.001) |
| SMVI–anomaly correlation | ρ = +0.831 (p < 0.001) |
| Second harmonic onset | h/H₀ > 0.35 → F₂ > 15% |

## 8. Expected Outputs
- ✅ Complete seven-parameter computation framework
- ✅ NSWE solver optimized for real-time operation
- ✅ Validation suite against 23 historical events
- ✅ BECF pre-computed maps for 180 global bays
- ✅ REST API and WebSocket for real-time data access
- ✅ Interactive dashboard for monitoring
- ✅ Complete documentation and research paper
- ✅ Open-source code on multiple platforms

## 9. Performance Metrics
| Metric | Value |
|--------|-------|
| Run-up Prediction Accuracy | 91.3% |
| Threat Detection Rate | 96.4% |
| False Alert Rate | 3.1% |
| Mean Lead Time | 67 minutes |
| Run-up RMSE | 11.7% |

## 10. Technical Specifications

| Component | Technology |
|-----------|------------|
| Core Solver | Fortran 90 (f2py) |
| Framework | Python 3.10+ |
| Database | TimescaleDB + PostgreSQL |
| Cache | Redis |
| API | FastAPI + JWT |
| Dashboard | Streamlit |
| Container | Docker + Kubernetes |
| CI/CD | GitLab CI |

## 11. Repository Access

| Platform | URL |
|----------|-----|
| **GitLab (primary)** | [gitlab.com/gitdeeper4/tsu-wave](https://gitlab.com/gitdeeper4/tsu-wave) |
| **GitHub (mirror)** | [github.com/gitdeeper4/tsu-wave](https://github.com/gitdeeper4/tsu-wave) |
| **Codeberg (mirror)** | [codeberg.org/gitdeeper4/tsu-wave](https://codeberg.org/gitdeeper4/tsu-wave) |
| **Bitbucket (mirror)** | [bitbucket.org/gitdeeper7/tsu-wave](https://bitbucket.org/gitdeeper7/tsu-wave) |

## 12. Documentation
- **Research Paper**: [TSU_WAVE_Research_Paper.md](TSU_WAVE_Research_Paper.md)
- **Website**: [tsu-wave.netlify.app](https://tsu-wave.netlify.app)
- **Documentation**: [tsu-wave.netlify.app/documentation](https://tsu-wave.netlify.app/documentation)
- **Dashboard**: [tsu-wave.netlify.app/dashboard](https://tsu-wave.netlify.app/dashboard)

---

**Principal Investigator**: Samir Baladi  
**Contact**: gitdeeper@gmail.com  
**ORCID**: 0009-0003-8903-0029  
**Last Updated**: February 17, 2026  
**Version**: 1.0.0  

*"The physics of long-wave shoaling, bathymetric energy focusing, and hydrodynamic front instability are deterministic and measurable in real time."*
