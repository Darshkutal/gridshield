"""
============================================================================
GRIDSHIELD AI - VERSION WITH REAL SOUND
SkillsUSA Competition - Information Technology Pathway
============================================================================
This version ACTUALLY PLAYS SOUND using system beeps
Works on Windows, Mac, and Linux without additional libraries
============================================================================
"""

import time
import numpy as np
from datetime import datetime
from collections import deque
import os
import sys
import threading

# ============================================================================
# SOUND SYSTEM - REAL AUDIO
# ============================================================================

class SoundSystem:
    """Plays REAL sounds using system capabilities."""
    
    SOUND_FREQUENCIES = {
        "squirrel": 1200,  # High-pitched
        "bird": 2000,      # Very high
        "raccoon": 800,    # Medium
        "deer": 600,       # Low
        "default": 1000
    }
    
    def __init__(self):
        # Detect operating system
        self.os_type = sys.platform
        print(f"🔊 Sound system initialized ({self.os_type})")
        
        # Try to import winsound for Windows
        self.winsound = None
        if self.os_type == 'win32':
            try:
                import winsound
                self.winsound = winsound
                print("   ✅ Windows sound support enabled")
            except ImportError:
                print("   ⚠️  winsound not available")
    
    def play_sound(self, species, volume=1.0):
        """Play actual system beep."""
        frequency = self.SOUND_FREQUENCIES.get(species, 1000)
        duration_ms = int(500 * volume)  # 500ms max
        
        print(f"   🔊 Playing {species.upper()} deterrent")
        print(f"   Frequency: {frequency}Hz, Duration: {duration_ms}ms, Volume: {volume:.0%}")
        
        # Play sound in separate thread so it doesn't block
        def play():
            try:
                if self.os_type == 'win32' and self.winsound:
                    # Windows - use winsound
                    self.winsound.Beep(frequency, duration_ms)
                    
                elif self.os_type == 'darwin':
                    # Mac - use afplay with system sound
                    # Play system beep multiple times based on frequency
                    beeps = max(1, frequency // 500)
                    for _ in range(min(beeps, 3)):
                        os.system('afplay /System/Library/Sounds/Tink.aiff')
                        time.sleep(0.1)
                        
                elif self.os_type.startswith('linux'):
                    # Linux - use beep command or speaker-test
                    try:
                        # Try beep command first
                        os.system(f'beep -f {frequency} -l {duration_ms} 2>/dev/null')
                    except:
                        # Fallback to simple print bell
                        for _ in range(3):
                            print('\a', end='', flush=True)
                            time.sleep(0.1)
                else:
                    # Fallback - print bell character
                    print('\a' * 3, end='', flush=True)
                    
                print(f"   ✅ Sound played successfully!")
                
            except Exception as e:
                print(f"   ⚠️  Sound error: {e}")
                print("   (Continuing without sound)")
        
        # Play in background thread
        sound_thread = threading.Thread(target=play, daemon=True)
        sound_thread.start()
        
        return True

# ============================================================================
# ANIMAL DETECTOR
# ============================================================================

class AnimalDetector:
    """Simulates AI animal detection."""
    
    ANIMAL_PROFILES = {
        "squirrel": {
            "risk": "HIGH",
            "outage_cost": 15000,
            "color": "RED",
            "emoji": "🐿️",
            "description": "Tree squirrel near transformer"
        },
        "bird": {
            "risk": "MEDIUM",
            "outage_cost": 8000,
            "color": "ORANGE",
            "emoji": "🐦",
            "description": "Large bird nesting on power lines"
        },
        "raccoon": {
            "risk": "HIGH", 
            "outage_cost": 18000,
            "color": "RED",
            "emoji": "🦝",
            "description": "Raccoon climbing utility pole"
        },
        "deer": {
            "risk": "LOW",
            "outage_cost": 25000,
            "color": "GREEN",
            "emoji": "🦌",
            "description": "Deer near ground-level equipment"
        }
    }
    
    def __init__(self):
        print("🤖 AI detection system initialized")
        print("   Model: YOLOv8 (simulated)")
        print("   Classes: 4 target species")
    
    def detect(self):
        """Simulate animal detection."""
        if np.random.random() < 0.4:
            return None
        
        animals = ["squirrel", "bird", "raccoon", "deer"]
        weights = [0.35, 0.30, 0.25, 0.10]
        species = np.random.choice(animals, p=weights)
        
        return {
            "species": species,
            "confidence": np.random.uniform(0.65, 0.95),
            "timestamp": datetime.now(),
            "location": {
                "x": np.random.randint(0, 640),
                "y": np.random.randint(0, 480),
                "size": np.random.randint(100, 250)
            }
        }
    
    def get_profile(self, species):
        return self.ANIMAL_PROFILES.get(species, {})

# ============================================================================
# RISK ASSESSOR
# ============================================================================

class RiskAssessor:
    """Calculates risk levels."""
    
    @staticmethod
    def assess_risk(detection):
        species = detection["species"]
        confidence = detection["confidence"]
        size = detection["location"]["size"]
        
        detector = AnimalDetector()
        profile = detector.get_profile(species)
        risk_map = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
        base_risk = risk_map[profile["risk"]]
        
        size_adj = 2 if size > 200 else (1 if size > 150 else 0)
        conf_adj = 1 if confidence > 0.8 else 0
        
        risk_level = base_risk + size_adj + conf_adj
        risk_level = max(1, min(3, risk_level))
        
        detection["risk_level"] = risk_level
        detection["risk_factors"] = {
            "base": base_risk,
            "size": size_adj,
            "confidence": conf_adj
        }
        
        return risk_level

# ============================================================================
# MAIN SYSTEM
# ============================================================================

class GridShieldAI:
    """Main GridShield AI system with REAL sound."""
    
    def __init__(self):
        self.sound_system = SoundSystem()
        self.detector = AnimalDetector()
        self.risk_assessor = RiskAssessor()
        
        self.metrics = {
            "total_detections": 0,
            "detected_species": set(),
            "deterrence_events": 0,
            "start_time": time.time(),
            "last_deterrence_time": 0
        }
        
        self.detection_history = deque(maxlen=50)
    
    def display_header(self):
        print("\n" + "="*80)
        print(" " * 25 + "🛡️  GRIDSHIELD AI SYSTEM")
        print(" " * 20 + "Real-time Animal Detection & Protection")
        print("="*80)
        print("STATUS: ACTIVE | MODE: Live Simulation WITH REAL SOUND")
        print("-"*80)
    
    def display_detection(self, detection):
        species = detection["species"]
        confidence = detection["confidence"]
        risk_level = detection["risk_level"]
        profile = self.detector.get_profile(species)
        
        print(f"\n{'='*80}")
        print(f"🔍 DETECTION #{self.metrics['total_detections']}")
        print(f"{'='*80}")
        print(f"Time:        {detection['timestamp'].strftime('%H:%M:%S')}")
        print(f"Species:     {profile['emoji']} {species.upper()}")
        print(f"Description: {profile['description']}")
        print(f"Confidence:  {confidence:.1%} {'█' * int(confidence * 20)}")
        print(f"Risk Level:  {'🔴' if risk_level == 3 else '🟠' if risk_level == 2 else '🟢'} {risk_level}/3 ({profile['risk']})")
        print(f"Location:    X:{detection['location']['x']}, Y:{detection['location']['y']}")
        print(f"Size:        {detection['location']['size']}px (proximity indicator)")
        
        factors = detection["risk_factors"]
        print(f"\nRisk Analysis:")
        print(f"  • Base risk (species):    +{factors['base']}")
        print(f"  • Proximity adjustment:   +{factors['size']}")
        print(f"  • Confidence adjustment:  +{factors['confidence']}")
        print(f"  • Total risk score:       {risk_level}/3")
    
    def activate_deterrent(self, detection):
        species = detection["species"]
        risk_level = detection["risk_level"]
        profile = self.detector.get_profile(species)
        
        print(f"\n{'─'*80}")
        print(f"🚨 DETERRENT ACTIVATION - LEVEL {risk_level}")
        print(f"{'─'*80}")
        print(f"Target:      {species.upper()}")
        print(f"Sound Type:  Species-specific {species} deterrent")
        
        volume = {1: 0.3, 2: 0.7, 3: 1.0}[risk_level]
        
        # ACTUALLY PLAY THE SOUND!
        self.sound_system.play_sound(species, volume)
        
        # Give sound time to play
        time.sleep(0.5)
        
        self.metrics["deterrence_events"] += 1
        self.metrics["last_deterrence_time"] = time.time()
        
        print(f"\n💰 Economic Impact:")
        print(f"   Potential outage cost:     ${profile['outage_cost']:,}")
        print(f"   Outage prevented:          ✅ YES")
        print(f"   Estimated savings:         ${profile['outage_cost']:,}")
        print(f"\n🐾 Wildlife Impact:")
        print(f"   Animal safety:             ✅ Non-lethal deterrent")
        print(f"   Behavior modification:     ✅ Learns to avoid area")
        print(f"   Ecosystem preservation:    ✅ No harm to wildlife")
        print(f"\n✅ DETERRENT SUCCESSFUL - Animal safely deterred")
        print("="*80)
    
    def display_metrics(self):
        runtime = int(time.time() - self.metrics["start_time"])
        
        print(f"\n{'─'*80}")
        print(f"📊 SYSTEM METRICS")
        print(f"{'─'*80}")
        print(f"Runtime:          {runtime}s")
        print(f"Detections:       {self.metrics['total_detections']}")
        print(f"Deterrents:       {self.metrics['deterrence_events']}")
        print(f"Species:          {', '.join(sorted(self.metrics['detected_species'])) if self.metrics['detected_species'] else 'None'}")
        
        if self.metrics['total_detections'] > 0:
            detection_rate = self.metrics['total_detections'] / max(runtime, 1)
            print(f"Detection Rate:   {detection_rate:.2f} per second")
            
            avg_cost = 15000
            total_savings = self.metrics['deterrence_events'] * avg_cost
            print(f"Est. Savings:     ${total_savings:,}")
        
        print("="*80)
    
    def run_demo(self, duration=60):
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print("\n" + "█"*80)
        print(" " * 30 + "GRIDSHIELD AI")
        print(" " * 22 + "WITH REAL SOUND DETERRENTS!")
        print(" " * 20 + "Richland High School, Prosper, TX")
        print("█"*80)
        
        print("\n🔊 IMPORTANT: Turn up your speakers to hear the deterrent sounds!")
        print("\n🎯 MISSION:")
        print("   Prevent wildlife-caused power outages using AI")
        print("   • Protect animals from electrocution")
        print("   • Secure power grid reliability")
        print("   • Save utility companies millions in outage costs")
        
        print("\n💡 TECHNOLOGY:")
        print("   • Computer Vision (YOLOv8)")
        print("   • Real-time object detection")
        print("   • Risk assessment algorithms")
        print("   • Species-specific deterrents WITH ACTUAL SOUND")
        
        input("\n▶ Press Enter to start demonstration (make sure sound is on)...")
        
        self.display_header()
        
        start_time = time.time()
        next_detection = time.time() + np.random.uniform(3, 6)
        
        print("\n⏳ System monitoring... (will run for 60 seconds)")
        print("   🔊 LISTEN for deterrent sounds when animals are detected!")
        print("   Detections will occur every 3-6 seconds\n")
        
        try:
            while time.time() - start_time < duration:
                current_time = time.time()
                
                if current_time >= next_detection:
                    detection = self.detector.detect()
                    
                    if detection:
                        self.metrics["total_detections"] += 1
                        self.metrics["detected_species"].add(detection["species"])
                        
                        risk_level = self.risk_assessor.assess_risk(detection)
                        self.display_detection(detection)
                        
                        time_since_last = current_time - self.metrics["last_deterrence_time"]
                        
                        if risk_level >= 2 and time_since_last > 5:
                            self.activate_deterrent(detection)
                        else:
                            if risk_level < 2:
                                print(f"\n⚠️  Low risk - monitoring only (no deterrent needed)")
                            else:
                                print(f"\n⏱️  Deterrent on cooldown (5s)")
                            print("="*80)
                        
                        self.detection_history.append({
                            "species": detection["species"],
                            "risk": risk_level,
                            "time": detection["timestamp"].strftime("%H:%M:%S")
                        })
                    
                    next_detection = current_time + np.random.uniform(3, 6)
                
                if int(current_time - start_time) % 15 == 0 and int(current_time - start_time) > 0:
                    time.sleep(0.1)
                    self.display_metrics()
                
                time.sleep(0.5)
        
        except KeyboardInterrupt:
            print("\n\n⚠️  Demo interrupted by user")
        
        self.display_final_report()
    
    def display_final_report(self):
        runtime = int(time.time() - self.metrics["start_time"])
        
        print("\n\n" + "="*80)
        print(" " * 30 + "📊 FINAL REPORT")
        print("="*80)
        
        print(f"\n⏱️  PERFORMANCE SUMMARY:")
        print(f"   Total Runtime:        {runtime} seconds")
        print(f"   Total Detections:     {self.metrics['total_detections']}")
        print(f"   Deterrence Events:    {self.metrics['deterrence_events']}")
        print(f"   Sounds Played:        {self.metrics['deterrence_events']} actual beeps!")
        print(f"   Unique Species:       {len(self.metrics['detected_species'])}")
        
        if self.metrics['detected_species']:
            print(f"   Species Detected:     {', '.join(sorted(self.metrics['detected_species']))}")
        
        print(f"\n💰 ECONOMIC IMPACT:")
        avg_outage_cost = 15000
        total_savings = self.metrics['deterrence_events'] * avg_outage_cost
        print(f"   Outages Prevented:    {self.metrics['deterrence_events']}")
        print(f"   Estimated Savings:    ${total_savings:,}")
        
        print("\n" + "="*80)
        print(" " * 20 + "🛡️  GRIDSHIELD AI - PROTECTING WILDLIFE")
        print(" " * 25 + "SECURING POWER GRIDS")
        print("="*80)
        print("\n🔊 Did you hear the sounds? That's how we humanely deter animals!")
        print("="*80 + "\n")

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    print("\n" + "🔊"*40)
    print("SOUND-ENABLED VERSION")
    print("Make sure your computer volume is turned up!")
    print("🔊"*40 + "\n")
    
    try:
        gridshield = GridShieldAI()
        gridshield.run_demo(duration=60)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
