# TSU-WAVE Installation Guide

## System Requirements

### Minimum Requirements
- **CPU**: 4 cores, 2.5 GHz
- **RAM**: 8 GB
- **Storage**: 20 GB free space
- **OS**: Ubuntu 20.04+, Debian 11+, macOS 12+, Windows 10+ (WSL2)

### Recommended Requirements
- **CPU**: 16+ cores, 3.0+ GHz
- **RAM**: 32+ GB
- **Storage**: 100+ GB SSD
- **OS**: Ubuntu 22.04 LTS or equivalent

### Software Prerequisites
- Python 3.10 or higher
- PostgreSQL 14+ with TimescaleDB extension
- Redis 7+
- Docker 20.10+ (optional, for containerized deployment)
- Git

---

## Installation Methods

## Method 1: Quick Install (pip) - Coming Soon
```bash
# Once available on PyPI
pip install tsu-wave
```

---

Method 2: Source Installation

Step 1: Clone the Repository

```bash
# From GitLab (primary)
git clone https://gitlab.com/gitdeeper4/tsu-wave.git
cd tsu-wave

# Or from GitHub (mirror)
git clone https://github.com/gitdeeper4/tsu-wave.git
cd tsu-wave
```

Step 2: Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On Linux/macOS
# or
venv\Scripts\activate     # On Windows (WSL2 recommended)
```

Step 3: Install Dependencies

```bash
# Install required packages
pip install --upgrade pip
pip install -r requirements.txt

# Install development dependencies (optional)
pip install -r requirements-dev.txt
```

Step 4: Compile Fortran NSWE Solver

```bash
# Navigate to core directory
cd src/core

# Compile Fortran code with f2py
f2py -c nswe_solver.f90 -m nswe_solver

# Return to project root
cd ../..
```

Step 5: Configure the System

```bash
# Copy example configuration
cp config/config.example.yml config/config.yml

# Edit configuration file with your settings
nano config/config.yml  # or vim, emacs, etc.
```

Step 6: Set Up Database

```bash
# Create PostgreSQL database
sudo -u postgres psql <<EOF
CREATE DATABASE tsuwave;
CREATE USER tsuwave_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE tsuwave TO tsuwave_user;
\c tsuwave
CREATE EXTENSION IF NOT EXISTS timescaledb;
