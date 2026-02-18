# TSU-WAVE Deployment Guide

## Quick Deployment Options

### 1. Local Installation
```bash
# Clone repository
git clone https://gitlab.com/gitdeeper4/tsu-wave.git
cd tsu-wave

# Install dependencies
pip install -r requirements.txt

# Configure
cp config/config.example.yml config/config.yml
# Edit config.yml with your settings

# Run
python src/main.py
```

2. Docker Deployment

```bash
# Using Docker Compose
docker-compose up -d

# Services:
# - tsu-wave-core: NSWE solver
# - tsu-wave-api: FastAPI server
# - tsu-wave-dash: Streamlit dashboard
# - postgresql: TimescaleDB
# - redis: Cache
# - nginx: Reverse proxy
```

3. Netlify Deployment

```bash
# Website already configured in netlify.toml
netlify deploy --prod
```

4. API Access

```bash
# REST API
curl https://api.tsu-wave.io/v1/events/active

# WebSocket
wss://api.tsu-wave.io/ws/v1/realtime
```

Documentation

Full deployment guide: tsu-wave.netlify.app/documentation

Contact: gitdeeper@gmail.com
