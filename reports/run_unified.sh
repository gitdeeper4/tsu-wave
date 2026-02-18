#!/bin/bash
# TSU-WAVE Unified Report Runner

echo "🌊 TSU-WAVE Unified Reporting System"
echo "===================================="

case $1 in
    daily)
        echo "📅 Generating unified daily report..."
        python3 unified_report_system.py daily
        ;;
    all|"")
        echo "📊 Generating all reports..."
        python3 unified_report_system.py all
        ;;
    *)
        echo "Usage: ./run_unified.sh [daily|all]"
        ;;
esac
