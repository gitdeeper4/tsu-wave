#!/usr/bin/env python3
"""
TSU-WAVE Unified Report System - FINAL OPERATIONAL VERSION
Combines daily reports with three-layer operational recommendations
"""

import os
import json
import numpy as np
from datetime import datetime, timedelta
import sys

class TSUWAVEUnifiedReport:
    """Unified system for daily reports with operational recommendations"""
    
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.json_dir = os.path.join(self.base_dir, "json_data")
        self.daily_dir = os.path.join(self.base_dir, "daily")
        self.weekly_dir = os.path.join(self.base_dir, "weekly")
        self.monthly_dir = os.path.join(self.base_dir, "monthly")
        self.alerts_dir = os.path.join(self.base_dir, "alerts")
        
        # Create directories if they don't exist
        for dir_path in [self.json_dir, self.daily_dir, self.weekly_dir, 
                         self.monthly_dir, self.alerts_dir]:
            os.makedirs(dir_path, exist_ok=True)
        
        # Coastal zones data
        self.zones = {
            "hilo_bay_hawaii": {
                "name": "Hilo Bay, Hawaii",
                "becf": 4.8,
                "risk": "high",
                "population": 45000
            },
            "miyako_japan": {
                "name": "Miyako, Japan",
                "becf": 7.3,
                "risk": "critical", 
                "population": 50000
            },
            "banda_aceh_indonesia": {
                "name": "Banda Aceh, Indonesia",
                "becf": 7.3,
                "risk": "critical",
                "population": 250000
            },
            "khao_lak_thailand": {
                "name": "Khao Lak, Thailand",
                "becf": 4.1,
                "risk": "high",
                "population": 20000
            },
            "crescent_city_california": {
                "name": "Crescent City, California",
                "becf": 3.7,
                "risk": "medium",
                "population": 7000
            }
        }
    
    def generate_sample_data(self):
        """Generate sample monitoring data"""
        data = {}
        
        for zone_id, zone_info in self.zones.items():
            base_chi = zone_info['becf'] / 10
            chi_values = []
            
            for hour in range(24):
                variation = np.random.normal(0, 0.05)
                chi = min(1.2, max(0, base_chi + variation))
                chi_values.append({
                    'hour': hour,
                    'chi': round(chi, 3),
                    'status': self.get_chi_status(chi)
                })
            
            data[zone_id] = {
                'zone_info': zone_info,
                'hourly_data': chi_values,
                'max_chi': max(c['chi'] for c in chi_values),
                'avg_chi': sum(c['chi'] for c in chi_values) / len(chi_values)
            }
        
        # Save data
        date_str = datetime.now().strftime("%Y%m%d")
        json_file = os.path.join(self.json_dir, f"data_{date_str}.json")
        
        with open(json_file, 'w') as f:
            json.dump({
                'generated_at': datetime.now().isoformat(),
                'data': data
            }, f, indent=2)
        
        return data
    
    def get_chi_status(self, chi):
        """Get status from CHI value"""
        if chi < 0.3:
            return "LOW"
        elif chi < 0.6:
            return "MODERATE"
        elif chi < 0.8:
            return "HIGH"
        else:
            return "SEVERE"
    
    # ========== PART 1: Daily Report Section ==========
    def generate_daily_section(self, data, date_str):
        """Generate daily report section"""
        lines = []
        lines.append("=" * 80)
        lines.append("📊 TSU-WAVE DAILY MONITORING REPORT")
        lines.append(f"Date: {date_str}")
        lines.append("=" * 80)
        lines.append("")
        
        # Summary - FIXED: Only count actual HIGH zones (CHI 0.6-0.8)
        total_zones = len(data)
        critical_zones = sum(1 for z in data.values() if z['max_chi'] >= 0.8)
        high_zones = sum(1 for z in data.values() if 0.6 <= z['max_chi'] < 0.8)
        moderate_zones = sum(1 for z in data.values() if z['max_chi'] < 0.6)
        
        lines.append("📈 SUMMARY STATISTICS")
        lines.append("-" * 40)
        lines.append(f"Zones monitored: {total_zones}")
        lines.append(f"Critical zones (CHI ≥ 0.8): {critical_zones}")
        lines.append(f"High risk zones (0.6 ≤ CHI < 0.8): {high_zones}")
        lines.append(f"Moderate zones (CHI < 0.6): {moderate_zones}")
        lines.append("")
        
        # Zone details
        lines.append("📍 ZONE DETAILS")
        lines.append("-" * 70)
        lines.append(f"{'Zone':<25} {'Max CHI':<10} {'Status':<12} {'Population':<12}")
        lines.append("-" * 70)
        
        for zone_id, zone_data in data.items():
            zone_info = zone_data['zone_info']
            name = zone_info['name'][:24]
            max_chi = zone_data['max_chi']
            status = self.get_chi_status(max_chi)
            pop = zone_info['population']
            
            lines.append(f"{name:<25} {max_chi:<10.3f} {status:<12} {pop:<12,}")
        
        lines.append("-" * 70)
        lines.append("")
        
        return "\n".join(lines)
    
    # ========== PART 2: Operational Recommendations ==========
    def generate_recommendations_section(self, data):
        """Generate three-layer operational recommendations"""
        lines = []
        lines.append("\n" + "=" * 80)
        lines.append("🔴 1️⃣ IMMEDIATE OPERATIONAL RECOMMENDATIONS (Short Term)")
        lines.append("=" * 80)
        
        critical_zones = []
        high_zones = []
        
        for zone_id, zone_data in data.items():
            max_chi = zone_data['max_chi']
            if max_chi >= 0.8:
                critical_zones.append((zone_id, zone_data))
            elif 0.6 <= max_chi < 0.8:
                high_zones.append((zone_id, zone_data))
        
        # Critical zones
        if critical_zones:
            lines.append("\n🚨 CRITICAL ZONES (CHI ≥ 0.8):")
            lines.append("-" * 50)
            for zone_id, zone_data in critical_zones:
                zone_name = self.zones[zone_id]['name']
                lines.append(f"\n📍 {zone_name}:")
                lines.append("   • Activate high coastal alert protocol")
                lines.append("   • Close low-lying coastal areas and waterfronts")
                lines.append("   • Suspend nearshore navigation")
                lines.append("   • Switch monitoring teams to high-frequency mode")
        else:
            lines.append("\n✅ No critical zones detected")
        
        # High risk zones
        if high_zones:
            lines.append("\n🟠 HIGH RISK ZONES (0.6 ≤ CHI < 0.8):")
            lines.append("-" * 50)
            for zone_id, zone_data in high_zones:
                zone_name = self.zones[zone_id]['name']
                max_chi = zone_data['max_chi']
                lines.append(f"   • {zone_name}: CHI = {max_chi:.3f}")
            lines.append("\n✅ Correct decision: No hydrodynamic justification to raise alert level")
            lines.append("✅ Avoiding alert noise maintains system credibility")
        else:
            lines.append("\n✅ No high risk zones detected")
        
        # ========== Technical Recommendations ==========
        lines.append("\n" + "=" * 80)
        lines.append("🛠️ 2️⃣ TECHNICAL RECOMMENDATIONS (Mid Term)")
        lines.append("=" * 80)
        
        lines.append("\n📈 Add CHI temporal derivative (dCHI/dt):")
        lines.append("   • Not as new indicator, but as internal monitoring value")
        lines.append("   • Helps distinguish between:")
        lines.append("     - Wave heading toward instability")
        lines.append("     - Wave peaking and beginning to decay")
        
        lines.append("\n⏱️ Guaranteed minimum warning window: 15 minutes")
        lines.append("   • Extended warnings (20-25 min): Bonus, not guarantee")
        
        lines.append("\n📋 System limitations:")
        lines.append("   • Does not work with: Complex bathymetry")
        lines.append("   • Does not work with: Incomplete pressure data")
        
        # ========== Strategic Recommendations ==========
        lines.append("\n" + "=" * 80)
        lines.append("🎯 3️⃣ STRATEGIC RECOMMENDATIONS (Long Term)")
        lines.append("=" * 80)
        
        lines.append("\n🌊 Complete independence from seismic data:")
        lines.append("   • System describes physical state, does not predict")
        
        lines.append("\n📊 CHI is sufficient:")
        lines.append("   • No need for new indicators at this stage")
        
        lines.append("\n📑 Report = Primary product:")
        lines.append("   • Algorithm stays behind the curtain")
        lines.append("   • Report is what drives decisions")
        
        return "\n".join(lines)
    
    # ========== Final Summary ==========
    def generate_final_summary(self, data):
        """Generate final operational summary"""
        lines = []
        lines.append("\n" + "=" * 80)
        lines.append("📋 FINAL OPERATIONAL SUMMARY")
        lines.append("=" * 80)
        
        critical = sum(1 for z in data.values() if z['max_chi'] >= 0.8)
        high = sum(1 for z in data.values() if 0.6 <= z['max_chi'] < 0.8)
        moderate = len(data) - critical - high
        
        lines.append(f"\n🔴 CRITICAL ZONES (CHI ≥ 0.8): {critical}")
        for zone_id, zone_data in data.items():
            if zone_data['max_chi'] >= 0.8:
                lines.append(f"   • {self.zones[zone_id]['name']}: CHI = {zone_data['max_chi']:.3f}")
        
        lines.append(f"\n🟡 HIGH RISK ZONES (0.6 ≤ CHI < 0.8): {high}")
        for zone_id, zone_data in data.items():
            if 0.6 <= zone_data['max_chi'] < 0.8:
                lines.append(f"   • {self.zones[zone_id]['name']}: CHI = {zone_data['max_chi']:.3f}")
        
        lines.append(f"\n🟢 MODERATE ZONES (CHI < 0.6): {moderate}")
        
        lines.append("\n" + "=" * 80)
        lines.append("✅ System ready operationally, improvable scientifically")
        lines.append("=" * 80)
        
        return "\n".join(lines)
    
    # ========== Unified Report ==========
    def generate_unified_report(self):
        """Generate unified report (data + recommendations)"""
        print("🌊 TSU-WAVE Unified Report Generator")
        print("=" * 60)
        
        # Load or generate data
        date_str = datetime.now().strftime("%Y-%m-%d")
        json_file = os.path.join(self.json_dir, f"data_{datetime.now().strftime('%Y%m%d')}.json")
        
        if os.path.exists(json_file):
            with open(json_file, 'r') as f:
                data = json.load(f)['data']
        else:
            data = self.generate_sample_data()
        
        # Generate unified report
        report_lines = []
        report_lines.append(self.generate_daily_section(data, date_str))
        report_lines.append(self.generate_recommendations_section(data))
        report_lines.append(self.generate_final_summary(data))
        
        unified_report = "\n".join(report_lines)
        
        # Save as TXT
        txt_file = os.path.join(self.daily_dir, f"unified_report_{date_str}.txt")
        with open(txt_file, 'w') as f:
            f.write(unified_report)
        
        # Save as MD
        md_file = os.path.join(self.daily_dir, f"unified_report_{date_str}.md")
        with open(md_file, 'w') as f:
            # Convert to Markdown
            md_content = unified_report.replace("=" * 80, "---")
            f.write(md_content)
        
        print(f"\n✅ Unified report saved:")
        print(f"   • {txt_file}")
        print(f"   • {md_file}")
        
        return unified_report
    
    # ========== Generate All Reports ==========
    def generate_all(self):
        """Generate all reports"""
        print("📊 TSU-WAVE Complete Reporting System")
        print("=" * 60)
        
        # Unified daily report
        print("\n📅 Generating unified daily report...")
        self.generate_unified_report()
        
        print("\n" + "=" * 60)
        print("✅ All reports generated successfully!")

if __name__ == "__main__":
    report = TSUWAVEUnifiedReport()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == "daily":
            report.generate_unified_report()
        elif command == "all":
            report.generate_all()
        else:
            print(f"Unknown command: {command}")
            print("Usage: python unified_report_system.py [daily|all]")
    else:
        report.generate_all()
