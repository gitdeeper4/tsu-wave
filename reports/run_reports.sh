#!/bin/bash
# TSU-WAVE Report Generator Script

echo "🌊 TSU-WAVE Report Generator"
echo "============================"

case $1 in
    daily)
        echo "📅 Generating daily report..."
        python3 generate_reports.py daily
        ;;
    weekly)
        echo "📆 Generating weekly report..."
        python3 generate_reports.py weekly
        ;;
    monthly)
        echo "🗓️ Generating monthly report..."
        python3 generate_reports.py monthly
        ;;
    alerts)
        echo "🚨 Checking alerts..."
        python3 generate_reports.py alerts
        ;;
    all|"")
        echo "📊 Generating all reports..."
        python3 generate_reports.py all
        ;;
    *)
        echo "Usage: ./run_reports.sh [daily|weekly|monthly|alerts|all]"
        ;;
esac
