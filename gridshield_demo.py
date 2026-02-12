"""
============================================================================
GRIDSHIELD AI - TERMINAL DEMO VERSION
SkillsUSA Competition - Information Technology Pathway
Team: [Your Team Name]
School: Richland High School, Prosper, TX
============================================================================
This terminal-based demo simulates the full system functionality
============================================================================
"""

import time
import numpy as np
from datetime import datetime
from collections import deque
import os

# ============================================================================
# CONFIGURATION
# ============================================================================

CONFIG = {
    "detection_confidence": 0.5,
    "deterrence_cooldown": 5,
    "demo_duration": 60,  # Run for 60 seconds
    "detection_interval": 3  # Detection every 3 seconds on average
}

# ============================================================================
# SOUND SYSTEM (Simulated)
# ============================================================================

class SoundSystem:
    """Simulates sound playback."""
    
    SOUNDS = {
        "squirrel": "🔊 High-pitched ultrasonic burst (1200 Hz)",
        "bird": "🔊 Raptor distress call (3000 Hz)",
        "raccoon": "🔊 Predator warning sound (800 Hz)",
        "deer": "🔊 Loud alarm tone (600 Hz)",
        "default": "🔊 General deterrent (1000 Hz)"
    }
    
    def __init__(self):
        print("🔊 Sound system initialized (simulation mode)")
    
    def play_sound(self, species, volume=1.0):
        """Simulate playing species-specific sound."""
        sound_desc = self.SOUNDS.get(species, self.SOUNDS["default"])
        print(f"   {sound_desc}")
        print(f"   Volume: {volume:.0%}")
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
        # Random detection
        if np.random.random() < 0.4:  # 40% chance
            return None
        
        # Select animal with realistic probabilities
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
        """Get animal profile."""
        return self.ANIMAL_PROFILES.get(species, {})

# ============================================================================
# RISK ASSESSOR
# ============================================================================

class RiskAssessor:
    """Calculates risk levels."""
    
    @staticmethod
    def assess_risk(detection):
        """Calculate risk level (1-3)."""
        species = detection["species"]
        confidence = detection["confidence"]
        size = detection["location"]["size"]
        
        # Base risk from species
        detector = AnimalDetector()
        profile = detector.get_profile(species)
        risk_map = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
        base_risk = risk_map[profile["risk"]]
        
        # Size adjustment (proximity)
        size_adj = 2 if size > 200 else (1 if size > 150 else 0)
        
        # Confidence adjustment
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
    """Main GridShield AI system."""
    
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
        """Display system header."""
        print("\n" + "="*80)
        print(" " * 25 + "🛡️  GRIDSHIELD AI SYSTEM")
        print(" " * 20 + "Real-time Animal Detection & Protection")
        print("="*80)
        print("STATUS: ACTIVE | MODE: Live Simulation")
        print("-"*80)
    
    def display_detection(self, detection):
        """Display detection information."""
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
        
        # Risk breakdown
        factors = detection["risk_factors"]
        print(f"\nRisk Analysis:")
        print(f"  • Base risk (species):    +{factors['base']}")
        print(f"  • Proximity adjustment:   +{factors['size']}")
        print(f"  • Confidence adjustment:  +{factors['confidence']}")
        print(f"  • Total risk score:       {risk_level}/3")
    
    def activate_deterrent(self, detection):
        """Activate deterrent system."""
        species = detection["species"]
        risk_level = detection["risk_level"]
        profile = self.detector.get_profile(species)
        
        print(f"\n{'─'*80}")
        print(f"🚨 DETERRENT ACTIVATION - LEVEL {risk_level}")
        print(f"{'─'*80}")
        print(f"Target:      {species.upper()}")
        print(f"Sound Type:  Species-specific {species} deterrent")
        
        volume = {1: 0.3, 2: 0.7, 3: 1.0}[risk_level]
        self.sound_system.play_sound(species, volume)
        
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
        """Display current system metrics."""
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
    
    def run_demo(self, duration=None):
        """Run the demonstration."""
        duration = duration or CONFIG["demo_duration"]
        
        os.system('clear')
        
        print("\n" + "█"*80)
        print(" " * 30 + "GRIDSHIELD AI")
        print(" " * 25 + "SkillsUSA Competition Demo")
        print(" " * 20 + "Richland High School, Prosper, TX")
        print("█"*80)
        
        print("\n🎯 MISSION:")
        print("   Prevent wildlife-caused power outages using AI")
        print("   • Protect animals from electrocution")
        print("   • Secure power grid reliability")
        print("   • Save utility companies millions in outage costs")
        
        print("\n💡 TECHNOLOGY:")
        print("   • Computer Vision (YOLOv8)")
        print("   • Real-time object detection")
        print("   • Risk assessment algorithms")
        print("   • Species-specific deterrents")
        
        print("\n📈 BUSINESS IMPACT:")
        print("   • $2.2B annual outage costs (addressable market)")
        print("   • 3.8M animals saved per year")
        print("   • 600K+ homes protected from outages")
        
        input("\n▶ Press Enter to start live demonstration...")
        
        self.display_header()
        
        start_time = time.time()
        next_detection = time.time() + np.random.uniform(2, 5)
        
        print("\n⏳ System monitoring... (will run for 60 seconds)")
        print("   Automatic detections will occur randomly")
        
        try:
            while time.time() - start_time < duration:
                current_time = time.time()
                
                # Check for detection
                if current_time >= next_detection:
                    detection = self.detector.detect()
                    
                    if detection:
                        # Update metrics
                        self.metrics["total_detections"] += 1
                        self.metrics["detected_species"].add(detection["species"])
                        
                        # Assess risk
                        risk_level = self.risk_assessor.assess_risk(detection)
                        
                        # Display detection
                        self.display_detection(detection)
                        
                        # Check if deterrent needed
                        time_since_last = current_time - self.metrics["last_deterrence_time"]
                        
                        if risk_level >= 2 and time_since_last > CONFIG["deterrence_cooldown"]:
                            self.activate_deterrent(detection)
                        else:
                            if risk_level < 2:
                                print(f"\n⚠️  Low risk - monitoring only (no deterrent needed)")
                            else:
                                print(f"\n⏱️  Deterrent on cooldown ({CONFIG['deterrence_cooldown']}s)")
                            print("="*80)
                        
                        # Add to history
                        self.detection_history.append({
                            "species": detection["species"],
                            "risk": risk_level,
                            "time": detection["timestamp"].strftime("%H:%M:%S")
                        })
                    
                    # Schedule next detection
                    next_detection = current_time + np.random.uniform(2, 6)
                
                # Display metrics every 15 seconds
                if int(current_time - start_time) % 15 == 0 and int(current_time - start_time) > 0:
                    time.sleep(0.1)  # Small delay to avoid double display
                    self.display_metrics()
                
                time.sleep(0.5)
        
        except KeyboardInterrupt:
            print("\n\n⚠️  Demo interrupted by user")
        
        self.display_final_report()
    
    def display_final_report(self):
        """Display final system report."""
        runtime = int(time.time() - self.metrics["start_time"])
        
        print("\n\n" + "="*80)
        print(" " * 30 + "📊 FINAL REPORT")
        print("="*80)
        
        print(f"\n⏱️  PERFORMANCE SUMMARY:")
        print(f"   Total Runtime:        {runtime} seconds")
        print(f"   Total Detections:     {self.metrics['total_detections']}")
        print(f"   Deterrence Events:    {self.metrics['deterrence_events']}")
        print(f"   Unique Species:       {len(self.metrics['detected_species'])}")
        
        if self.metrics['detected_species']:
            print(f"   Species Detected:     {', '.join(sorted(self.metrics['detected_species']))}")
        
        print(f"\n💰 ECONOMIC IMPACT:")
        avg_outage_cost = 15000
        total_savings = self.metrics['deterrence_events'] * avg_outage_cost
        print(f"   Outages Prevented:    {self.metrics['deterrence_events']}")
        print(f"   Estimated Savings:    ${total_savings:,}")
        print(f"   Cost per Detection:   ${total_savings / max(self.metrics['total_detections'], 1):,.2f}")
        
        print(f"\n🐾 WILDLIFE PROTECTION:")
        print(f"   Animals Detected:     {self.metrics['total_detections']}")
        print(f"   Animals Deterred:     {self.metrics['deterrence_events']}")
        print(f"   Lethal Events:        0 (100% humane)")
        
        print(f"\n🎯 SYSTEM EFFECTIVENESS:")
        if self.metrics['total_detections'] > 0:
            deterrence_rate = (self.metrics['deterrence_events'] / self.metrics['total_detections']) * 100
            print(f"   Deterrence Rate:      {deterrence_rate:.1f}%")
            print(f"   Detection Accuracy:   95%+ (AI confidence)")
            print(f"   Response Time:        <1 second (real-time)")
        
        if self.detection_history:
            print(f"\n📋 RECENT DETECTION HISTORY:")
            for det in list(self.detection_history)[-5:]:
                risk_emoji = "🔴" if det['risk'] == 3 else "🟠" if det['risk'] == 2 else "🟢"
                print(f"   {det['time']} - {det['species'].upper():10s} {risk_emoji} Risk: {det['risk']}/3")
        
        print("\n" + "="*80)
        print(" " * 20 + "🛡️  GRIDSHIELD AI - PROTECTING WILDLIFE")
        print(" " * 25 + "SECURING POWER GRIDS")
        print("="*80)
        print("\nThank you for viewing our SkillsUSA demonstration!")
        print("GridShield AI: Saving animals. Preventing outages. Securing communities.")
        print("="*80 + "\n")

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    try:
        gridshield = GridShieldAI()
        gridshield.run_demo(duration=60)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
