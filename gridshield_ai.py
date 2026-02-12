"""
============================================================================
GRIDSHIELD AI - DEMO VERSION (No Camera/Network Required)
SkillsUSA Competition - Information Technology Pathway
Team: [Your Team Name]
School: Richland High School, Prosper, TX
============================================================================
This demo version simulates the full system without requiring:
- Physical webcam
- Network access for downloading YOLO models
- Audio hardware for pygame
============================================================================
"""

import cv2
import time
import numpy as np
from datetime import datetime
import os
from collections import deque

# ============================================================================
# CONFIGURATION
# ============================================================================

CONFIG = {
    "window_title": "🛡️ GRIDSHIELD AI - Real-time Animal Detection",
    "frame_width": 640,
    "frame_height": 480,
    "detection_confidence": 0.5,
    "deterrence_cooldown": 5,
    "demo_mode": True,
    "use_simulation": True  # Always true for demo
}

# ============================================================================
# SIMPLIFIED SOUND SYSTEM (Simulation)
# ============================================================================

class SoundSystem:
    """Simulates sound playback for demo."""
    
    def __init__(self):
        self.sounds = {
            "squirrel": "High-pitched ultrasonic burst",
            "bird": "Raptor distress call",
            "raccoon": "Predator warning sound",
            "deer": "Loud alarm tone",
            "default": "General deterrent"
        }
        print("🔊 Sound system initialized (simulation mode)")
    
    def play_sound(self, species, volume=1.0):
        """Simulate playing species-specific sound."""
        sound_desc = self.sounds.get(species, self.sounds["default"])
        print(f"   🎵 Playing: {sound_desc} at {volume:.0%} volume")
        return True

# ============================================================================
# AI DETECTION SYSTEM
# ============================================================================

class AnimalDetector:
    """Simulates animal detection."""
    
    ANIMAL_PROFILES = {
        "squirrel": {
            "risk": "HIGH",
            "outage_cost": 15000,
            "sound": "squirrel",
            "color": (0, 0, 255),  # Red (BGR)
            "emoji": "🐿️"
        },
        "bird": {
            "risk": "MEDIUM",
            "outage_cost": 8000,
            "sound": "bird",
            "color": (0, 165, 255),  # Orange
            "emoji": "🐦"
        },
        "raccoon": {
            "risk": "HIGH", 
            "outage_cost": 18000,
            "sound": "raccoon",
            "color": (0, 0, 255),  # Red
            "emoji": "🦝"
        },
        "deer": {
            "risk": "LOW",
            "outage_cost": 25000,
            "sound": "deer",
            "color": (0, 255, 0),  # Green
            "emoji": "🦌"
        }
    }
    
    def __init__(self):
        self.detection_counter = 0
        print("🤖 AI detection system initialized (simulation mode)")
    
    def detect(self, frame):
        """Simulate realistic animal detection."""
        self.detection_counter += 1
        
        # Simulate detection every 30-60 frames with variation
        if self.detection_counter % np.random.randint(30, 60) != 0:
            return []
        
        # 60% chance of detection when counter triggers
        if np.random.random() > 0.4:
            return []
        
        # Random animal selection with realistic weights
        animals = ["squirrel", "bird", "raccoon", "deer"]
        weights = [0.35, 0.30, 0.25, 0.10]  # Squirrels and birds more common
        species = np.random.choice(animals, p=weights)
        
        # Create realistic bounding box
        h, w = frame.shape[:2]
        box_size = np.random.randint(100, 250)
        x1 = np.random.randint(0, w - box_size)
        y1 = np.random.randint(0, h - box_size)
        x2 = x1 + box_size
        y2 = y1 + box_size
        
        return [{
            "species": species,
            "confidence": np.random.uniform(0.65, 0.95),
            "bbox": [x1, y1, x2, y2],
            "timestamp": datetime.now(),
            "simulated": True
        }]
    
    def get_animal_profile(self, species):
        """Get profile information for a species."""
        return self.ANIMAL_PROFILES.get(species, {
            "risk": "MEDIUM",
            "outage_cost": 10000,
            "sound": "default",
            "color": (255, 255, 255),
            "emoji": "❓"
        })

# ============================================================================
# RISK ASSESSMENT ENGINE
# ============================================================================

class RiskAssessor:
    """Calculates risk levels for detected animals."""
    
    @staticmethod
    def calculate_risk(detection, frame_shape):
        """Calculate risk level (1-3) based on detection."""
        species = detection["species"]
        bbox = detection["bbox"]
        
        # Get frame dimensions
        frame_h, frame_w = frame_shape[:2]
        frame_area = frame_w * frame_h
        
        # Calculate animal size in frame
        bbox_w = bbox[2] - bbox[0]
        bbox_h = bbox[3] - bbox[1]
        bbox_area = bbox_w * bbox_h
        size_ratio = bbox_area / frame_area
        
        # Get base risk from species profile
        detector = AnimalDetector()
        profile = detector.get_animal_profile(species)
        base_risk = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}[profile["risk"]]
        
        # Adjust based on size (larger = closer = higher risk)
        if size_ratio > 0.25:
            size_adjustment = 2
        elif size_ratio > 0.1:
            size_adjustment = 1
        else:
            size_adjustment = 0
        
        # Adjust based on confidence
        confidence_adjustment = 1 if detection["confidence"] > 0.8 else 0
        
        # Calculate final risk (1-3 scale)
        risk_level = base_risk + size_adjustment + confidence_adjustment
        risk_level = max(1, min(3, risk_level))
        
        detection["risk_level"] = risk_level
        detection["size_ratio"] = size_ratio
        
        return risk_level

# ============================================================================
# VISUALIZATION SYSTEM
# ============================================================================

class Visualizer:
    """Handles all visual display and annotations."""
    
    @staticmethod
    def draw_detection(frame, detection):
        """Draw detection box and information on frame."""
        species = detection["species"]
        bbox = detection["bbox"]
        confidence = detection["confidence"]
        risk_level = detection.get("risk_level", 1)
        
        detector = AnimalDetector()
        profile = detector.get_animal_profile(species)
        
        # Risk-based colors
        risk_colors = {
            1: (0, 255, 0),      # Green
            2: (0, 165, 255),    # Orange
            3: (0, 0, 255)       # Red
        }
        
        color = risk_colors.get(risk_level, profile["color"])
        x1, y1, x2, y2 = bbox
        
        # Draw bounding box
        thickness = 3 if risk_level >= 2 else 2
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
        
        # Label
        label = f"{profile['emoji']} {species.upper()} {confidence:.0%}"
        (text_width, text_height), baseline = cv2.getTextSize(
            label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
        )
        
        # Label background
        cv2.rectangle(frame, 
                     (x1, y1 - text_height - 10),
                     (x1 + text_width, y1),
                     color, -1)
        
        # Label text
        cv2.putText(frame, label, (x1, y1 - 5),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Risk indicator
        risk_text = f"RISK: {risk_level}/3"
        cv2.putText(frame, risk_text, (x1, y2 + 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        # Confidence bar
        bar_width = int((x2 - x1) * confidence)
        cv2.rectangle(frame, (x1, y2 + 25), (x1 + bar_width, y2 + 30),
                     color, -1)
        
        return frame
    
    @staticmethod
    def draw_dashboard(frame, metrics, system_status):
        """Draw dashboard overlay on frame."""
        h, w = frame.shape[:2]
        
        # Semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 140), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title
        title = "GRIDSHIELD AI - ANIMAL PROTECTION SYSTEM"
        cv2.putText(frame, title, (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Status
        status_color = (0, 255, 0) if system_status == "ACTIVE" else (0, 0, 255)
        cv2.putText(frame, f"STATUS: {system_status}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 2)
        
        # Metrics
        y_pos = 90
        metrics_text = [
            f"Detections: {metrics['total_detections']}",
            f"Deterrents: {metrics['deterrence_events']}",
            f"Species: {len(metrics['detected_species'])}",
            f"Runtime: {metrics['runtime']}s"
        ]
        
        for text in metrics_text:
            cv2.putText(frame, text, (10, y_pos),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            y_pos += 25
        
        # Instructions
        instructions = [
            "DEMO MODE - Simulated Detections",
            "Press 'Q' to quit",
            "Press 'S' to force detection",
            "Press SPACE for stats"
        ]
        
        y_pos = 60
        for text in instructions:
            cv2.putText(frame, text, (w - 280, y_pos),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 0), 1)
            y_pos += 20
        
        return frame

# ============================================================================
# MAIN GRIDSHIELD AI SYSTEM
# ============================================================================

class GridShieldAI:
    """Main system class."""
    
    def __init__(self):
        print("\n" + "="*70)
        print("INITIALIZING GRIDSHIELD AI SYSTEM")
        print("="*70)
        
        self.sound_system = SoundSystem()
        self.detector = AnimalDetector()
        self.visualizer = Visualizer()
        self.risk_assessor = RiskAssessor()
        
        self.system_status = "INITIALIZING"
        self.is_running = False
        
        self.metrics = {
            "total_detections": 0,
            "detected_species": set(),
            "deterrence_events": 0,
            "start_time": time.time(),
            "last_detection_time": 0,
            "last_deterrence_time": 0
        }
        
        self.detection_history = deque(maxlen=100)
        
        print("✅ All systems initialized")
        print("="*70)
    
    def process_detection(self, detection, frame):
        """Process a single detection event."""
        species = detection["species"]
        confidence = detection["confidence"]
        
        self.metrics["total_detections"] += 1
        self.metrics["detected_species"].add(species)
        self.metrics["last_detection_time"] = time.time()
        
        # Calculate risk
        risk_level = self.risk_assessor.calculate_risk(detection, frame.shape)
        
        # Log detection
        detection_log = {
            "species": species,
            "confidence": confidence,
            "risk_level": risk_level,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        self.detection_history.append(detection_log)
        
        print(f"\n🔍 DETECTION #{self.metrics['total_detections']}")
        print(f"   Species: {species.upper()}")
        print(f"   Confidence: {confidence:.1%}")
        print(f"   Risk Level: {risk_level}/3")
        
        # Check if deterrent should be activated
        current_time = time.time()
        time_since_last = current_time - self.metrics["last_deterrence_time"]
        
        if risk_level >= 2 and time_since_last > CONFIG["deterrence_cooldown"]:
            self.activate_deterrent(species, risk_level, detection)
        
        return detection
    
    def activate_deterrent(self, species, risk_level, detection):
        """Activate deterrent sound."""
        print(f"\n🚨 ACTIVATING DETERRENT LEVEL {risk_level}")
        
        profile = self.detector.get_animal_profile(species)
        sound_type = profile["sound"]
        
        volume_levels = {1: 0.3, 2: 0.7, 3: 1.0}
        volume = volume_levels.get(risk_level, 0.5)
        
        print(f"   Sound Type: {sound_type.upper()}")
        print(f"   Volume: {volume:.0%}")
        
        success = self.sound_system.play_sound(sound_type, volume)
        
        if success:
            self.metrics["deterrence_events"] += 1
            self.metrics["last_deterrence_time"] = time.time()
            
            outage_cost = profile.get("outage_cost", 10000)
            print(f"   💰 Potential savings: ${outage_cost:,}")
            print(f"   ✅ Deterrence successful!")
        
        return success
    
    def create_simulated_frame(self):
        """Create a simulated camera frame."""
        # Create a gradient background
        frame = np.zeros((CONFIG["frame_height"], CONFIG["frame_width"], 3), dtype=np.uint8)
        
        # Add gradient (sky to ground)
        for i in range(CONFIG["frame_height"]):
            intensity = int(30 + (i / CONFIG["frame_height"]) * 40)
            frame[i, :] = [intensity, intensity + 10, intensity + 5]
        
        # Add some noise for realism
        noise = np.random.randint(0, 15, frame.shape, dtype=np.uint8)
        frame = cv2.add(frame, noise)
        
        # Add utility pole simulation
        pole_x = CONFIG["frame_width"] // 3
        cv2.rectangle(frame, (pole_x, 100), (pole_x + 30, CONFIG["frame_height"]), 
                     (60, 50, 40), -1)
        
        # Add power lines
        for y in [120, 160, 200]:
            cv2.line(frame, (0, y), (CONFIG["frame_width"], y), (80, 80, 80), 2)
        
        return frame
    
    def run(self):
        """Main system loop."""
        self.system_status = "ACTIVE"
        self.is_running = True
        
        print("\n" + "="*70)
        print("GRIDSHIELD AI SYSTEM ACTIVE")
        print("="*70)
        print("System running in simulation mode")
        print("• Detections will appear automatically")
        print("• Press 'S' to force a detection")
        print("• Press 'Q' to quit")
        print("• Press SPACE for detailed stats")
        print("="*70 + "\n")
        
        last_frame_time = time.time()
        fps = 0
        
        while self.is_running:
            # Create simulated frame
            frame = self.create_simulated_frame()
            
            # Detect animals
            detections = self.detector.detect(frame)
            
            # Process detections
            for detection in detections:
                detection = self.process_detection(detection, frame)
                frame = self.visualizer.draw_detection(frame, detection)
            
            # Calculate FPS
            current_time = time.time()
            fps = 0.9 * fps + 0.1 * (1 / max(current_time - last_frame_time, 0.001))
            last_frame_time = current_time
            
            # Update metrics
            self.metrics["runtime"] = int(current_time - self.metrics["start_time"])
            self.metrics["fps"] = fps
            
            # Draw dashboard
            frame = self.visualizer.draw_dashboard(frame, self.metrics, self.system_status)
            
            # Add FPS counter
            cv2.putText(frame, f"FPS: {fps:.1f}", (CONFIG["frame_width"] - 100, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            
            # Display frame
            cv2.imshow(CONFIG["window_title"], frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q') or key == 27:
                break
            elif key == ord('s'):
                self.force_detection(frame)
            elif key == ord(' '):
                self.show_stats()
        
        self.cleanup()
    
    def force_detection(self, frame):
        """Force a detection for demonstration."""
        print("\n🎬 FORCING DETECTION FOR DEMO")
        
        animals = ["squirrel", "bird", "raccoon", "deer"]
        species = np.random.choice(animals)
        
        h, w = frame.shape[:2]
        box_size = np.random.randint(150, 250)
        x1 = np.random.randint(0, w - box_size)
        y1 = np.random.randint(0, h - box_size)
        
        detection = {
            "species": species,
            "confidence": np.random.uniform(0.80, 0.95),
            "bbox": [x1, y1, x1 + box_size, y1 + box_size],
            "timestamp": datetime.now(),
            "simulated": True
        }
        
        self.process_detection(detection, frame)
    
    def show_stats(self):
        """Display detailed statistics."""
        print("\n" + "="*70)
        print("📊 DETAILED SYSTEM STATISTICS")
        print("="*70)
        print(f"Runtime: {self.metrics['runtime']} seconds")
        print(f"Total Detections: {self.metrics['total_detections']}")
        print(f"Deterrence Events: {self.metrics['deterrence_events']}")
        print(f"Species Detected: {', '.join(sorted(self.metrics['detected_species'])) if self.metrics['detected_species'] else 'None'}")
        print(f"Detection Rate: {self.metrics['total_detections'] / max(self.metrics['runtime'], 1):.2f} per second")
        
        if self.detection_history:
            print("\nRecent Detections:")
            for det in list(self.detection_history)[-5:]:
                print(f"  {det['timestamp']} - {det['species']} (Risk: {det['risk_level']}/3)")
        
        print("="*70)
    
    def cleanup(self):
        """Clean up system resources."""
        print("\n" + "="*70)
        print("SHUTTING DOWN GRIDSHIELD AI SYSTEM")
        print("="*70)
        
        self.is_running = False
        self.system_status = "SHUTDOWN"
        
        cv2.destroyAllWindows()
        
        self.print_final_report()
    
    def print_final_report(self):
        """Print final performance report."""
        print("\n📊 FINAL SYSTEM PERFORMANCE REPORT")
        print("="*70)
        print(f"Total Runtime: {self.metrics['runtime']} seconds")
        print(f"Total Detections: {self.metrics['total_detections']}")
        print(f"Deterrence Events: {self.metrics['deterrence_events']}")
        
        if self.metrics['detected_species']:
            print(f"Species Detected: {', '.join(sorted(self.metrics['detected_species']))}")
        
        avg_outage_cost = 15000
        potential_savings = self.metrics["deterrence_events"] * avg_outage_cost
        
        print(f"\n💰 ESTIMATED IMPACT:")
        print(f"   Outages Prevented: {self.metrics['deterrence_events']}")
        print(f"   Cost Savings: ${potential_savings:,}")
        print(f"   Animals Protected: {self.metrics['total_detections']}")
        
        print("\n" + "="*70)
        print("GRIDSHIELD AI - PROTECTING WILDLIFE. SECURING GRIDS. 🛡️")
        print("="*70)

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    os.system('clear')
    
    print("\n" + "█"*80)
    print(" " * 30 + "GRIDSHIELD AI")
    print(" " * 25 + "Real-time Animal Detection System")
    print(" " * 20 + "SkillsUSA Competition Demonstration")
    print("█"*80)
    
    print("\n" + "="*80)
    print("SYSTEM INFORMATION:")
    print("• Project: GridShield AI - AI-Powered Wildlife Protection")
    print("• Pathway: Information Technology")
    print("• School: Richland High School, Prosper, TX")
    print("• Purpose: Prevent wildlife-caused power outages using computer vision")
    print("\nSYSTEM CAPABILITIES:")
    print("✓ Real-time animal detection")
    print("✓ AI-powered species identification")
    print("✓ Risk assessment algorithms")
    print("✓ Automated deterrent activation")
    print("✓ Live analytics and visualization")
    print("="*80)
    
    input("\nPress Enter to start the demonstration...")
    
    try:
        gridshield = GridShieldAI()
        gridshield.run()
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demonstration interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*80)
    print("Thank you for viewing the GridShield AI demonstration!")
    print("="*80)
