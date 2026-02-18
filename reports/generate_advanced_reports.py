#!/usr/bin/env python3
"""
TSU-WAVE Advanced Report Generator
Generates detailed weekly and monthly reports with trends
"""

import os
import json
import numpy as np
from datetime import datetime, timedelta
import sys
from collections import defaultdict

class TSUWAVEAdvancedReports:
    """Generate advanced reports with trends and statistics"""
    
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.json_dir = os.path.join(self.base_dir, "json_data")
        self.weekly_dir = os.path.join(self.base_dir, "weekly")
        self.monthly_dir = os.path.join(self.base_dir, "monthly")
        
        # Create directories if they don't exist
        for dir_path in [self.weekly_dir, self.monthly_dir]:
            os.makedirs(dir_path, exist_ok=True)
        
        # Zone names mapping
        self.zone_names = {
            "hilo_bay_hawaii": "Hilo Bay, Hawaii",
            "miyako_japan": "Miyako, Japan",
            "banda_aceh_indonesia": "Banda Aceh, Indonesia",
            "khao_lak_thailand": "Khao Lak, Thailand",
            "crescent_city_california": "Crescent City, California"
        }
    
    def load_historical_data(self, days=30):
        """Load historical data from JSON files"""
        historical = defaultdict(list)
        
        for i in range(days):
            day = datetime.now() - timedelta(days=i)
            day_str = day.strftime("%Y%m%d")
            json_file = os.path.join(self.json_dir, f"data_{day_str}.json")
            
            if os.path.exists(json_file):
                try:
                    with open(json_file, 'r') as f:
                        data = json.load(f)
                        for zone_id, zone_data in data['data'].items():
                            historical[zone_id].append({
                                'date': day_str,
                                'max_chi': zone_data['max_chi'],
                                'avg_chi': zone_data['avg_chi']
                            })
                except:
                    print(f"⚠️ Could not read {json_file}")
        
        return historical
    
    def calculate_trends(self, values):
        """Calculate statistical trends"""
        if len(values) < 2:
            return "Insufficient data"
        
        # Simple trend calculation
        first_half = sum(values[:len(values)//2]) / (len(values)//2) if len(values)//2 > 0 else values[0]
        second_half = sum(values[len(values)//2:]) / (len(values)//2) if len(values)//2 > 0 else values[-1]
        
        if second_half > first_half * 1.1:
            return "📈 Increasing"
        elif second_half < first_half * 0.9:
            return "📉 Decreasing"
        else:
            return "➡️ Stable"
    
    def generate_weekly_report_advanced(self):
        """Generate detailed weekly report with trends"""
        historical = self.load_historical_data(7)
        date_str = datetime.now().strftime("%Y-%m-%d")
        week_range = f"{datetime.now().strftime('%Y%m%d')}_to_{(datetime.now()-timedelta(days=7)).strftime('%Y%m%d')}"
        
        # TXT Report
        txt_file = os.path.join(self.weekly_dir, f"weekly_advanced_{week_range}.txt")
        with open(txt_file, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("TSU-WAVE WEEKLY ADVANCED REPORT\n")
            f.write(f"Week ending: {date_str}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("📊 WEEKLY STATISTICS\n")
            f.write("-" * 40 + "\n")
            
            for zone_id, data_list in historical.items():
                if not data_list:
                    continue
                
                zone_name = self.zone_names.get(zone_id, zone_id)
                chi_values = [d['max_chi'] for d in data_list]
                
                f.write(f"\n{zone_name}:\n")
                f.write(f"  • Max CHI: {max(chi_values):.3f}\n")
                f.write(f"  • Min CHI: {min(chi_values):.3f}\n")
                f.write(f"  • Avg CHI: {sum(chi_values)/len(chi_values):.3f}\n")
                f.write(f"  • Trend: {self.calculate_trends(chi_values)}\n")
                
                # Risk assessment
                avg_chi = sum(chi_values)/len(chi_values)
                if avg_chi >= 0.8:
                    f.write(f"  • 🔴 CRITICAL RISK - Continuous monitoring required\n")
                elif avg_chi >= 0.6:
                    f.write(f"  • 🟠 HIGH RISK - Prepare for possible evacuation\n")
                elif avg_chi >= 0.3:
                    f.write(f"  • 🟡 MODERATE RISK - Standard monitoring\n")
                else:
                    f.write(f"  • 🟢 LOW RISK - Normal conditions\n")
            
            f.write("\n" + "=" * 80 + "\n")
        
        # MD Report
        md_file = os.path.join(self.weekly_dir, f"weekly_advanced_{week_range}.md")
        with open(md_file, 'w') as f:
            f.write(f"# 🌊 TSU-WAVE Weekly Advanced Report\n")
            f.write(f"**Week ending:** {date_str}\n\n")
            
            f.write("## 📊 Weekly Statistics\n\n")
            
            for zone_id, data_list in historical.items():
                if not data_list:
                    continue
                
                zone_name = self.zone_names.get(zone_id, zone_id)
                chi_values = [d['max_chi'] for d in data_list]
                
                f.write(f"### {zone_name}\n")
                f.write(f"- **Max CHI:** {max(chi_values):.3f}\n")
                f.write(f"- **Min CHI:** {min(chi_values):.3f}\n")
                f.write(f"- **Average CHI:** {sum(chi_values)/len(chi_values):.3f}\n")
                f.write(f"- **Trend:** {self.calculate_trends(chi_values)}\n")
                
                # Risk emoji
                avg_chi = sum(chi_values)/len(chi_values)
                if avg_chi >= 0.8:
                    f.write(f"- **Status:** 🔴 CRITICAL\n")
                elif avg_chi >= 0.6:
                    f.write(f"- **Status:** 🟠 HIGH\n")
                elif avg_chi >= 0.3:
                    f.write(f"- **Status:** 🟡 MODERATE\n")
                else:
                    f.write(f"- **Status:** 🟢 LOW\n")
                f.write("\n")
            
            f.write("---\n")
            f.write(f"*Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n")
        
        print(f"✅ Advanced weekly reports saved to weekly/")
        return txt_file, md_file
    
    def generate_monthly_report_advanced(self):
        """Generate detailed monthly report with comprehensive statistics"""
        historical = self.load_historical_data(30)
        date_str = datetime.now().strftime("%Y-%m")
        
        # TXT Report
        txt_file = os.path.join(self.monthly_dir, f"monthly_advanced_{date_str}.txt")
        with open(txt_file, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("TSU-WAVE MONTHLY ADVANCED REPORT\n")
            f.write(f"Month: {date_str}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("📊 MONTHLY STATISTICS\n")
            f.write("-" * 40 + "\n")
            
            total_alerts = 0
            critical_days = defaultdict(int)
            
            for zone_id, data_list in historical.items():
                if not data_list:
                    continue
                
                zone_name = self.zone_names.get(zone_id, zone_id)
                chi_values = [d['max_chi'] for d in data_list]
                
                # Count critical days
                critical = sum(1 for v in chi_values if v >= 0.8)
                high = sum(1 for v in chi_values if v >= 0.6)
                critical_days[zone_id] = critical
                total_alerts += critical + high
                
                f.write(f"\n{zone_name}:\n")
                f.write(f"  • Monthly Max CHI: {max(chi_values):.3f}\n")
                f.write(f"  • Monthly Min CHI: {min(chi_values):.3f}\n")
                f.write(f"  • Monthly Avg CHI: {sum(chi_values)/len(chi_values):.3f}\n")
                f.write(f"  • Std Deviation: {np.std(chi_values):.3f}\n")
                f.write(f"  • Critical days (CHI≥0.8): {critical}\n")
                f.write(f"  • High risk days (CHI≥0.6): {high}\n")
            
            f.write("\n" + "-" * 40 + "\n")
            f.write(f"📈 MONTHLY SUMMARY\n")
            f.write(f"Total alerts this month: {total_alerts}\n")
            if critical_days:
                f.write(f"Most critical zone: {max(critical_days, key=critical_days.get)}\n")
            f.write("=" * 80 + "\n")
        
        # MD Report
        md_file = os.path.join(self.monthly_dir, f"monthly_advanced_{date_str}.md")
        with open(md_file, 'w') as f:
            f.write(f"# 🌊 TSU-WAVE Monthly Advanced Report\n")
            f.write(f"**Month:** {date_str}\n\n")
            
            f.write("## 📊 Monthly Statistics\n\n")
            
            f.write("| Zone | Max CHI | Avg CHI | Std Dev | Critical Days |\n")
            f.write("|------|---------|---------|---------|---------------|\n")
            
            for zone_id, data_list in historical.items():
                if not data_list:
                    continue
                
                zone_name = self.zone_names.get(zone_id, zone_id)
                chi_values = [d['max_chi'] for d in data_list]
                critical = sum(1 for v in chi_values if v >= 0.8)
                
                f.write(f"| {zone_name} | {max(chi_values):.3f} | {sum(chi_values)/len(chi_values):.3f} | {np.std(chi_values):.3f} | {critical} |\n")
            
            f.write("\n## 📈 Monthly Trends\n\n")
            
            # Calculate overall trend
            all_chi = []
            for data_list in historical.values():
                all_chi.extend([d['max_chi'] for d in data_list])
            
            if all_chi and len(all_chi) >= 14:
                first_week = np.mean(all_chi[:7])
                last_week = np.mean(all_chi[-7:])
                
                f.write(f"- **First week average:** {first_week:.3f}\n")
                f.write(f"- **Last week average:** {last_week:.3f}\n")
                
                if last_week > first_week * 1.1:
                    f.write("- **Overall Trend:** 📈 Increasing risk\n")
                elif last_week < first_week * 0.9:
                    f.write("- **Overall Trend:** 📉 Decreasing risk\n")
                else:
                    f.write("- **Overall Trend:** ➡️ Stable\n")
            
            f.write("\n---\n")
            f.write(f"*Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n")
        
        print(f"✅ Advanced monthly reports saved to monthly/")
        return txt_file, md_file
    
    def generate_all_advanced(self):
        """Generate all advanced reports"""
        print("📊 TSU-WAVE Advanced Report Generator")
        print("=" * 40)
        
        print("\n📆 Generating advanced weekly report...")
        self.generate_weekly_report_advanced()
        
        print("\n🗓️ Generating advanced monthly report...")
        self.generate_monthly_report_advanced()
        
        print("\n" + "=" * 40)
        print("✅ All advanced reports generated successfully!")

if __name__ == "__main__":
    generator = TSUWAVEAdvancedReports()
    generator.generate_all_advanced()
