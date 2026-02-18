# TSU-WAVE Quick Start Guide

Get TSU-WAVE running in 5 minutes or less.

## 1. Quick Installation (Docker)

```bash
# Clone and run in one command
git clone https://gitlab.com/gitdeeper4/tsu-wave.git
cd tsu-wave
docker-compose up -d
```

That's it! Your TSU-WAVE system is now running at:

· Dashboard: http://localhost:8080
· API Docs: http://localhost:8000/docs

2. Try the Live Demo

Visit our live dashboard: tsu-wave.netlify.app/dashboard

3. Basic Python Usage

```python
from tsuwave import TSUWave

# Initialize
tsw = TSUWave()

# Get current Coastal Hazard Index for a zone
chi = tsw.get_chi(zone="hilo_bay_hawaii")
print(f"CHI: {chi:.3f}")

# Get all seven parameters
params = tsw.get_parameters(zone="hilo_bay_hawaii")
print(params)

# Run-up forecast
forecast = tsw.forecast_runup(zone="khao_lak", source="sumatra")
print(f"Predicted run-up: {forecast['height_m']}m")
```

4. API Quick Start

```bash
# Get active events
curl https://api.tsu-wave.io/v1/events/active

# Get parameters for an event
curl https://api.tsu-wave.io/v1/events/EV-2011-001/parameters
```

5. Command Line

```bash
# Monitor live events
tsu-wave monitor

# Compute CHI for a zone
tsu-wave chi --zone hilo_bay

# Validate against historical event
tsu-wave validate --event tohoku_2011
```

6. System Requirements (Minimal)

· Docker 20.10+ (for containerized install)
· Python 3.10+ (for source install)
· 4GB RAM free
· 10GB disk space

7. Need Help?

· Full documentation: tsu-wave.netlify.app/docs
· Issues: gitlab.com/gitdeeper4/tsu-wave/-/issues
· Email: gitdeeper@gmail.com

---

Last Updated: February 17, 2026
Version: 1.0.0
