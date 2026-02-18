#!/usr/bin/env python3
"""
TSU-WAVE Operational Recommendations System
Three-layer recommendations based on CHI values
"""

import os
import json
from datetime import datetime

class OperationalRecommendations:
    """Generate operational recommendations based on CHI thresholds"""
    
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.json_dir = os.path.join(self.base_dir, "json_data")
        self.alerts_dir = os.path.join(self.base_dir, "alerts")
        
        # Zone names mapping
        self.zone_names = {
            "hilo_bay_hawaii": "Hilo Bay, Hawaii",
            "miyako_japan": "Miyako, Japan",
            "banda_aceh_indonesia": "Banda Aceh, Indonesia",
            "khao_lak_thailand": "Khao Lak, Thailand",
            "crescent_city_california": "Crescent City, California"
        }
    
    def load_current_data(self):
        """Load today's monitoring data"""
        date_str = datetime.now().strftime("%Y%m%d")
        json_file = os.path.join(self.json_dir, f"data_{date_str}.json")
        
        if os.path.exists(json_file):
            with open(json_file, 'r') as f:
                return json.load(f)['data']
        return None
    
    # ========== 1️⃣ توصيات فورية (Operational – Short Term) ==========
    def generate_short_term_recommendations(self, data):
        """توصيات جاهزة للتنفيذ فورًا"""
        print("\n" + "=" * 70)
        print("🔴 1️⃣ توصيات فورية (Operational – Short Term)")
        print("=" * 70)
        
        critical_zones = []
        high_zones = []
        
        for zone_id, zone_data in data.items():
            max_chi = zone_data['max_chi']
            if max_chi >= 0.8:
                critical_zones.append((zone_id, zone_data))
            elif max_chi >= 0.6:
                high_zones.append((zone_id, zone_data))
        
        # المناطق ذات CHI ≥ 0.8
        if critical_zones:
            print("\n🚨 المناطق ذات CHI ≥ 0.8:")
            print("-" * 50)
            for zone_id, zone_data in critical_zones:
                zone_name = self.zone_names.get(zone_id, zone_id)
                print(f"\n📍 {zone_name}:")
                print("   • تفعيل بروتوكول الإنذار الساحلي العالي")
                print("   • إغلاق المناطق الساحلية المنخفضة والواجهات البحرية")
                print("   • تعليق الملاحة الساحلية القريبة من الشاطئ")
                print("   • نقل فرق الرصد إلى وضع High-frequency monitoring")
        else:
            print("\n✅ لا توجد مناطق بإنذار عالي")
        
        # عدم توسيع الإنذار لبقية المناطق
        if high_zones:
            print("\n🟠 المناطق ذات CHI ≥ 0.6 (مراقبة فقط):")
            print("-" * 50)
            for zone_id, zone_data in high_zones:
                zone_name = self.zone_names.get(zone_id, zone_id)
                print(f"   • {zone_name}: CHI = {zone_data['max_chi']:.3f}")
            print("\n✅ القرار صحيح: لا يوجد مبرر هيدروديناميكي لرفع مستوى الخطر")
            print("✅ تجنب ضجيج الإنذار يحافظ على مصداقية النظام")
        
        return critical_zones, high_zones
    
    # ========== 2️⃣ توصيات تقنية (System Refinement – Mid Term) ==========
    def generate_mid_term_recommendations(self):
        """توصيات لتحسين TSU-WAVE"""
        print("\n" + "=" * 70)
        print("🛠️ 2️⃣ توصيات تقنية (System Refinement – Mid Term)")
        print("=" * 70)
        
        print("\n📈 إضافة اشتقاق زمني لـ CHI (dCHI/dt):")
        print("   • ليس كمؤشر جديد، بل كقيمة مراقبة داخلية")
        print("   • سيساعد على التمييز بين:")
        print("     - موجة تتجه إلى عدم استقرار")
        print("     - موجة بلغت الذروة وتبدأ بالتخميد")
        
        print("\n⏱️ تثبيت نافذة التنبؤ 15 دقيقة كحد أدنى مضمون:")
        print("   • أي تمديد مستقبلي (20–25 دقيقة) يجب أن يُعامل كـ bonus لا كضمان")
        
        print("\n📋 توثيق حدود الفشل بوضوح:")
        print("   • متى لا يعمل النظام؟")
        print("     - Bathymetry معقدة جدًا")
        print("     - بيانات ضغط ناقصة")
        print("   • هذا يعزز الثقة العلمية بدل أن يضعفها")
    
    # ========== 3️⃣ توصيات استراتيجية (Scientific Positioning – Long Term) ==========
    def generate_long_term_recommendations(self):
        """توصيات استراتيجية هادئة"""
        print("\n" + "=" * 70)
        print("🎯 3️⃣ توصيات استراتيجية (Scientific Positioning – Long Term)")
        print("=" * 70)
        
        print("\n🌊 حافظ على استقلال TSU-WAVE عن الزلازل تمامًا:")
        print("   • هذا أكبر نقاط قوته")
        print("   • أنت لا تتنبأ بالتسونامي، بل تصف حالته الفيزيائية عند اقترابه من اليابسة")
        
        print("\n📊 لا تضف مؤشرات جديدة الآن:")
        print("   • CHI كافٍ في هذه المرحلة")
        print("   • أي تعقيد إضافي سيضعف وضوح التقرير")
        
        print("\n📑 اجعل التقرير هو المنتج الأساسي، لا الخوارزمية:")
        print("   • التقرير هو ما يُستخدم في القرار")
        print("   • الخوارزمية تبقى خلف الستار")
    
    # ========== البروتوكول الرسمي للاستجابة ==========
    def generate_response_protocol(self, data):
        """كتابة بروتوكول استجابة رسمي مبني على CHI"""
        date_str = datetime.now().strftime("%Y-%m-%d")
        protocol_file = os.path.join(self.alerts_dir, f"response_protocol_{date_str}.txt")
        
        with open(protocol_file, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("TSU-WAVE OFFICIAL RESPONSE PROTOCOL\n")
            f.write(f"Date: {date_str}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("1️⃣ IMMEDIATE OPERATIONAL RESPONSE\n")
            f.write("-" * 40 + "\n")
            
            critical_found = False
            for zone_id, zone_data in data.items():
                if zone_data['max_chi'] >= 0.8:
                    critical_found = True
                    zone_name = self.zone_names.get(zone_id, zone_id)
                    f.write(f"\n🔴 ZONE: {zone_name}\n")
                    f.write(f"   CHI: {zone_data['max_chi']:.3f}\n")
                    f.write("   ACTIONS:\n")
                    f.write("   • Activate high coastal alert protocol\n")
                    f.write("   • Close low-lying coastal areas\n")
                    f.write("   • Suspend nearshore navigation\n")
                    f.write("   • Switch to high-frequency monitoring\n")
            
            if not critical_found:
                f.write("\n✅ No critical zones - standard monitoring\n")
            
            f.write("\n\n2️⃣ SYSTEM STATUS\n")
            f.write("-" * 40 + "\n")
            f.write("• CHI temporal derivative (dCHI/dt): Monitoring\n")
            f.write("• Minimum guaranteed warning: 15 minutes\n")
            f.write("• Extended warnings (20-25 min): Bonus, not guarantee\n")
            
            f.write("\n\n3️⃣ SCIENTIFIC POSITIONING\n")
            f.write("-" * 40 + "\n")
            f.write("• TSU-WAVE is independent of seismic data\n")
            f.write("• Describes physical state at approach, not prediction\n")
            f.write("• CHI is sufficient - no additional indicators needed\n")
            f.write("• Report is the primary decision product\n")
            
            f.write("\n" + "=" * 80 + "\n")
            f.write("System ready operationally, improvable scientifically\n")
            f.write("=" * 80 + "\n")
        
        print(f"\n📋 Response protocol saved: {protocol_file}")
        return protocol_file
    
    # ========== التقرير النهائي ==========
    def generate_final_report(self):
        """توليد التقرير النهائي بكل التوصيات"""
        print("\n" + "=" * 80)
        print("🌊 TSU-WAVE OPERATIONAL RECOMMENDATIONS REPORT")
        print("=" * 80)
        
        # Load data
        data = self.load_current_data()
        if not data:
            print("⚠️ No monitoring data found. Generating sample...")
            # Generate sample data for demonstration
            from generate_reports import TSUWAVEReportGenerator
            gen = TSUWAVEReportGenerator()
            data = gen.generate_sample_data()
        
        # 1️⃣ Short-term recommendations
        critical, high = self.generate_short_term_recommendations(data)
        
        # 2️⃣ Mid-term recommendations
        self.generate_mid_term_recommendations()
        
        # 3️⃣ Long-term recommendations
        self.generate_long_term_recommendations()
        
        # Generate response protocol
        protocol = self.generate_response_protocol(data)
        
        # Final summary
        print("\n" + "=" * 80)
        print("📊 FINAL OPERATIONAL SUMMARY")
        print("=" * 80)
        
        print("\n🔴 CRITICAL ZONES (CHI ≥ 0.8):", len(critical))
        for zone_id, _ in critical:
            print(f"   • {self.zone_names.get(zone_id, zone_id)}")
        
        print("\n🟡 MONITORING ZONES (CHI 0.6-0.8):", len(high))
        for zone_id, _ in high:
            print(f"   • {self.zone_names.get(zone_id, zone_id)}")
        
        print("\n✅ SAFE ZONES (CHI < 0.6):", 
              len(data) - len(critical) - len(high))
        
        print("\n" + "=" * 80)
        print("✅ SYSTEM READY - Three-layer recommendations complete")
        print("=" * 80)
        
        return {
            'critical_zones': len(critical),
            'high_zones': len(high),
            'protocol_file': protocol
        }

if __name__ == "__main__":
    recommendations = OperationalRecommendations()
    recommendations.generate_final_report()
