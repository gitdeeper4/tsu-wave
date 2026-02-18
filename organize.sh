#!/bin/bash

# TSU-WAVE Project Organization Script
# This script organizes the project structure

echo "📁 TSU-WAVE Project Organization Script"
echo "========================================"

# Create directory structure
echo "📂 Creating directory structure..."

mkdir -p src/tsuwave
mkdir -p src/tsuwave/core
mkdir -p src/tsuwave/parameters
mkdir -p src/tsuwave/hazard
mkdir -p src/tsuwave/data
mkdir -p src/tsuwave/signals
mkdir -p src/tsuwave/api
mkdir -p src/tsuwave/dashboard
mkdir -p src/tsuwave/utils

mkdir -p tests/unit
mkdir -p tests/integration
mkdir -p tests/validation

mkdir -p docs/source
mkdir -p docs/build

mkdir -p data/bathymetry
mkdir -p data/becf_precomputed
mkdir -p data/validation_events
mkdir -p data/runup_surveys

mkdir -p notebooks
mkdir -p scripts
mkdir -p config
mkdir -p logs
mkdir -p output

mkdir -p deployment/docker
mkdir -p deployment/kubernetes
mkdir -p deployment/ansible

mkdir -p .github/workflows
mkdir -p .gitlab

echo "✅ Directory structure created"

# Create __init__.py files
echo "📝 Creating __init__.py files..."

touch src/tsuwave/__init__.py
touch src/tsuwave/core/__init__.py
touch src/tsuwave/parameters/__init__.py
touch src/tsuwave/hazard/__init__.py
touch src/tsuwave/data/__init__.py
touch src/tsuwave/signals/__init__.py
touch src/tsuwave/api/__init__.py
touch src/tsuwave/dashboard/__init__.py
touch src/tsuwave/utils/__init__.py

touch tests/__init__.py
touch tests/unit/__init__.py
touch tests/integration/__init__.py
touch tests/validation/__init__.py

echo "✅ __init__.py files created"

# Check for required files
echo "🔍 Checking required files..."

required_files=(
    "README.md"
    "LICENSE"
    "pyproject.toml"
    "setup.py"
    "setup.cfg"
    "requirements.txt"
    "requirements-dev.txt"
    ".gitignore"
    ".gitlab-ci.yml"
    "Dockerfile"
    "docker-compose.yml"
)

for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ $file (missing)"
    fi
done

# Check for documentation files
echo ""
echo "📚 Checking documentation files..."

docs_files=(
    "AUTHORS.md"
    "CHANGELOG.md"
    "CITATION.cff"
    "CONTRIBUTING.md"
    "DEPLOY.md"
    "DESCRIPTION.md"
    "INSTALL.md"
    "PROJECT_SUMMARY.md"
    "QUICK_START.md"
    "COMPLETION.md"
)

for file in "${docs_files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ $file (missing)"
    fi
done

# Check for research paper
echo ""
if [ -f "TSU_WAVE_Research_Paper.md" ]; then
    echo "✅ Research paper found: TSU_WAVE_Research_Paper.md"
else
    echo "❌ Research paper missing"
fi

# Summary
echo ""
echo "📊 Project Structure Summary"
echo "============================"
echo "Total Python files: $(find src -name "*.py" 2>/dev/null | wc -l)"
echo "Total Fortran files: $(find src -name "*.f90" 2>/dev/null | wc -l)"
echo "Total test files: $(find tests -name "test_*.py" 2>/dev/null | wc -l)"
echo "Total documentation files: $(find . -name "*.md" 2>/dev/null | wc -l)"
echo ""

echo "✅ Project organization complete!"
echo ""
echo "Next steps:"
echo "  1. Review the directory structure"
echo "  2. Add your Python modules to src/tsuwave/"
echo "  3. Add tests to tests/"
echo "  4. Run 'make test' to verify"
echo ""

chmod +x organize.sh
