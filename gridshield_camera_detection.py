"""
============================================================================
GRIDSHIELD AI - REAL CAMERA DETECTION VERSION
SkillsUSA Competition - Information Technology Pathway
============================================================================
This version uses YOUR ACTUAL WEBCAM to detect real animals!
- Uses YOLOv8 AI to detect animals in real-time
- Maps detected animals to GridShield species
- Plays species-specific deterrent sounds
- Shows live video with bounding boxes
============================================================================
"""

import time
import numpy as np
from datetime import datetime
from collections import deque
import os
import cv2
import threading
import struct
import wave

# ============================================================================
# SOUND GENERATOR - Creates realistic deterrent sounds
# ============================================================================

class SoundGenerator:
    """Generates realistic animal deterrent sound files."""
    
    def __init__(self):
        self.sounds_dir = "sounds"
        os.makedirs(self.sounds_dir, exist_ok=True)
        print("🔊 Generating realistic deterrent sounds...")
        self.create_all_sounds()
    
    def generate_wave_data(self, frequency, duration, sample_rate=44100):
        """Generate sine wave audio data."""
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, False)
        
        wave = np.sin(2 * np.pi * frequency * t)
        wave += 0.3 * np.sin(2 * np.pi * frequency * 2 * t)
        wave += 0.1 * np.sin(2 * np.pi * frequency * 3 * t)
        
        envelope = np.ones(num_samples)
        fade_samples = int(sample_rate * 0.01)
        envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
        envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
        
        wave = wave * envelope
        wave = wave / np.max(np.abs(wave))
        wave = (wave * 32767).astype(np.int16)
        
        return wave
    
    def create_pulsed_sound(self, frequency, duration, pulse_rate):
        """Create pulsed/warbling sound."""
        sample_rate = 44100
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, False)
        
        carrier = np.sin(2 * np.pi * frequency * t)
        pulse = (np.sin(2 * np.pi * pulse_rate * t) + 1) / 2
        wave = carrier * pulse
        
        envelope = np.ones(num_samples)
        fade_samples = int(sample_rate * 0.01)
        envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
        envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
        
        wave = wave * envelope
        wave = wave / np.max(np.abs(wave))
        wave = (wave * 32767).astype(np.int16)
        
        return wave
    
    def create_sweep_sound(self, start_freq, end_freq, duration):
        """Create frequency sweep."""
        sample_rate = 44100
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, False)
        
        freq = np.linspace(start_freq, end_freq, num_samples)
        phase = 2 * np.pi * np.cumsum(freq) / sample_rate
        wave = np.sin(phase)
        
        envelope = np.ones(num_samples)
        fade_samples = int(sample_rate * 0.01)
        envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
        envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
        
        wave = wave * envelope
        wave = wave / np.max(np.abs(wave))
        wave = (wave * 32767).astype(np.int16)
        
        return wave
    
    def save_wav(self, filename, audio_data, sample_rate=44100):
        """Save audio data as WAV file."""
        filepath = os.path.join(self.sounds_dir, filename)
        
        with wave.open(filepath, 'w') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            wav_file.writeframes(audio_data.tobytes())
        
        return filepath
    
    def create_all_sounds(self):
        """Create all animal deterrent sounds."""
        
        print("   🐿️  Creating squirrel deterrent (high-frequency pulses)...")
        squirrel_sound = self.create_pulsed_sound(frequency=2500, duration=0.8, pulse_rate=10)
        self.save_wav("squirrel.wav", squirrel_sound)
        
        print("   🐦 Creating bird deterrent (predator alarm)...")
        bird_sound = self.create_sweep_sound(start_freq=1800, end_freq=2800, duration=0.6)
        self.save_wav("bird.wav", bird_sound)
        
        print("   🦝 Creating raccoon deterrent (warning tone)...")
        raccoon_sound = self.create_pulsed_sound(frequency=800, duration=0.9, pulse_rate=5)
        self.save_wav("raccoon.wav", raccoon_sound)
        
        print("   🦌 Creating deer deterrent (alarm horn)...")
        deer_sound = self.create_sweep_sound(start_freq=400, end_freq=600, duration=1.0)
        self.save_wav("deer.wav", deer_sound)
        
        print("   🐱 Creating cat deterrent (similar to squirrel)...")
        cat_sound = self.create_pulsed_sound(frequency=2200, duration=0.7, pulse_rate=12)
        self.save_wav("cat.wav", cat_sound)
        
        print("   🐕 Creating dog deterrent (similar to raccoon)...")
        dog_sound = self.create_pulsed_sound(frequency=900, duration=0.8, pulse_rate=6)
        self.save_wav("dog.wav", dog_sound)
        
        print("   ⚡ Creating default deterrent...")
        default_sound = self.create_pulsed_sound(frequency=1500, duration=0.7, pulse_rate=8)
        self.save_wav("default.wav", default_sound)
        
        print("   ✅ All deterrent sounds created!")

# ============================================================================
# SOUND SYSTEM
# ============================================================================

class SoundSystem:
    """Plays realistic animal deterrent sounds."""
    
    def __init__(self):
        print("\n🔊 Initializing sound system...")
        self.generator = SoundGenerator()
        
        self.sound_files = {
            "squirrel": "sounds/squirrel.wav",
            "bird": "sounds/bird.wav",
            "raccoon": "sounds/raccoon.wav",
            "deer": "sounds/deer.wav",
            "cat": "sounds/cat.wav",
            "dog": "sounds/dog.wav",
            "default": "sounds/default.wav"
        }
        
        print("✅ Sound system ready!\n")
    
    def play_sound(self, species, volume=1.0):
        """Play species-specific deterrent sound."""
        sound_file = self.sound_files.get(species, self.sound_files["default"])
        
        print(f"   🔊 Playing {species.upper()} deterrent sound")
        print(f"   Volume: {volume:.0%}")
        
        def play():
            try:
                import sys
                if sys.platform == 'darwin':  # Mac
                    volume_arg = f"--volume {volume}"
                    os.system(f'afplay {volume_arg} "{sound_file}" 2>/dev/null &')
                elif sys.platform == 'win32':  # Windows
                    import winsound
                    winsound.PlaySound(sound_file, winsound.SND_FILENAME | winsound.SND_ASYNC)
                else:  # Linux
                    os.system(f'aplay "{sound_file}" 2>/dev/null &')
                
                print(f"   ✅ Deterrent sound playing!")
                
            except Exception as e:
                print(f"   ⚠️  Sound error: {e}")
        
        sound_thread = threading.Thread(target=play, daemon=True)
        sound_thread.start()
        
        return True

# ============================================================================
# REAL AI ANIMAL DETECTOR - Uses YOLOv8
# ============================================================================

class RealAnimalDetector:
    """Detects REAL animals using your webcam and YOLOv8 AI."""
    
    # COCO dataset class IDs that YOLOv8 can detect
    COCO_ANIMAL_CLASSES = {
        14: "bird",
        15: "cat",
        16: "dog",
        17: "horse",
        18: "sheep",
        19: "cow",
        20: "elephant",
        21: "bear",
        22: "zebra",
        23: "giraffe",
    }
    
    # Map COCO animals to GridShield species
    GRIDSHIELD_MAPPING = {
        "cat": "squirrel",      # Cats climb like squirrels
        "dog": "raccoon",       # Similar size to raccoons
        "bird": "bird",
        "horse": "deer",
        "sheep": "deer",
        "cow": "deer",
        "elephant": "deer",
        "bear": "raccoon",
        "zebra": "deer",
        "giraffe": "deer"
    }
    
    ANIMAL_PROFILES = {
        "squirrel": {
            "risk": "HIGH",
            "outage_cost": 15000,
            "emoji": "🐿️",
            "description": "Small climbing animal near transformer",
            "sound_desc": "High-frequency pulsed tone (2500Hz)"
        },
        "bird": {
            "risk": "MEDIUM",
            "outage_cost": 8000,
            "emoji": "🐦",
            "description": "Bird nesting on power lines",
            "sound_desc": "Raptor alarm sweep (1800-2800Hz)"
        },
        "raccoon": {
            "risk": "HIGH", 
            "outage_cost": 18000,
            "emoji": "🦝",
            "description": "Medium animal climbing utility pole",
            "sound_desc": "Warning tone pulses (800Hz)"
        },
        "deer": {
            "risk": "LOW",
            "outage_cost": 25000,
            "emoji": "🦌",
            "description": "Large animal near ground equipment",
            "sound_desc": "Deep alarm sweep (400-600Hz)"
        },
        "cat": {
            "risk": "MEDIUM",
            "outage_cost": 10000,
            "emoji": "🐱",
            "description": "Cat detected (potential climber)",
            "sound_desc": "High-frequency deterrent"
        },
        "dog": {
            "risk": "LOW",
            "outage_cost": 5000,
            "emoji": "🐕",
            "description": "Dog detected near equipment",
            "sound_desc": "Medium-frequency deterrent"
        }
    }
    
    def __init__(self):
        self.model = None
        self.use_yolo = self.load_yolo_model()
        
    def load_yolo_model(self):
        """Load YOLOv8 model for real detection."""
        try:
            print("🤖 Loading YOLOv8 AI model...")
            from ultralytics import YOLO
            
            # This will auto-download if not present (~6MB)
            self.model = YOLO('yolov8n.pt')
            print("   ✅ YOLOv8 loaded successfully!")
            print("   ✅ Can detect: birds, cats, dogs, and more!")
            return True
            
        except ImportError:
            print("   ⚠️  ultralytics not installed")
            print("   💡 Install with: pip install ultralytics")
            print("   ⚠️  Falling back to simulation mode")
            return False
        except Exception as e:
            print(f"   ⚠️  Could not load YOLO: {e}")
            print("   ⚠️  Falling back to simulation mode")
            return False
    
    def detect_from_frame(self, frame):
        """Detect animals in camera frame using REAL AI."""
        if not self.use_yolo or self.model is None:
            # Fallback to simulation
            return self.simulate_detection(frame)
        
        try:
            # Run YOLOv8 inference on the frame
            results = self.model(frame, verbose=False)[0]
            detections = []
            
            if results.boxes is not None:
                for box in results.boxes:
                    confidence = float(box.conf[0])
                    
                    # Only process detections above 50% confidence
                    if confidence >= 0.5:
                        class_id = int(box.cls[0])
                        
                        # Check if it's an animal we care about
                        if class_id in self.COCO_ANIMAL_CLASSES:
                            coco_animal = self.COCO_ANIMAL_CLASSES[class_id]
                            
                            # Map to GridShield species
                            gridshield_species = self.GRIDSHIELD_MAPPING.get(
                                coco_animal, coco_animal
                            )
                            
                            # Get bounding box coordinates
                            bbox = box.xyxy[0].cpu().numpy().astype(int)
                            
                            detections.append({
                                "species": gridshield_species,
                                "coco_species": coco_animal,  # Original detection
                                "confidence": confidence,
                                "bbox": bbox.tolist(),
                                "timestamp": datetime.now(),
                                "real_detection": True
                            })
                            
                            print(f"\n🎯 REAL DETECTION: {coco_animal.upper()} → {gridshield_species.upper()}")
                            print(f"   Confidence: {confidence:.1%}")
            
            return detections
            
        except Exception as e:
            print(f"⚠️  Detection error: {e}")
            return []
    
    def simulate_detection(self, frame):
        """Fallback simulation if YOLO not available."""
        if np.random.random() > 0.95:  # 5% chance per frame
            species = np.random.choice(["squirrel", "bird", "raccoon", "deer"])
            h, w = frame.shape[:2]
            size = np.random.randint(100, 200)
            x1 = np.random.randint(0, w - size)
            y1 = np.random.randint(0, h - size)
            
            return [{
                "species": species,
                "confidence": np.random.uniform(0.7, 0.9),
                "bbox": [x1, y1, x1 + size, y1 + size],
                "timestamp": datetime.now(),
                "real_detection": False
            }]
        return []
    
    def get_profile(self, species):
        """Get animal profile."""
        return self.ANIMAL_PROFILES.get(species, {
            "risk": "MEDIUM",
            "outage_cost": 10000,
            "emoji": "❓",
            "description": "Unknown animal",
            "sound_desc": "Default deterrent"
        })

# ============================================================================
# RISK ASSESSOR
# ============================================================================

class RiskAssessor:
    """Calculates risk levels."""
    
    @staticmethod
    def assess_risk(detection, frame_shape):
        species = detection["species"]
        confidence = detection["confidence"]
        bbox = detection["bbox"]
        
        # Calculate size (proximity indicator)
        frame_h, frame_w = frame_shape[:2]
        frame_area = frame_w * frame_h
        
        bbox_w = bbox[2] - bbox[0]
        bbox_h = bbox[3] - bbox[1]
        bbox_area = bbox_w * bbox_h
        size_ratio = bbox_area / frame_area
        
        detector = RealAnimalDetector()
        profile = detector.get_profile(species)
        risk_map = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
        base_risk = risk_map[profile["risk"]]
        
        # Size-based adjustment
        if size_ratio > 0.25:
            size_adj = 2
        elif size_ratio > 0.1:
            size_adj = 1
        else:
            size_adj = 0
        
        # Confidence adjustment
        conf_adj = 1 if confidence > 0.8 else 0
        
        risk_level = base_risk + size_adj + conf_adj
        risk_level = max(1, min(3, risk_level))
        
        detection["risk_level"] = risk_level
        detection["size_ratio"] = size_ratio
        
        return risk_level

# ============================================================================
# VISUALIZATION
# ============================================================================

class Visualizer:
    """Draw detection boxes on video."""
    
    @staticmethod
    def draw_detection(frame, detection):
        """Draw bounding box and info."""
        species = detection["species"]
        bbox = detection["bbox"]
        confidence = detection["confidence"]
        risk_level = detection.get("risk_level", 1)
        
        detector = RealAnimalDetector()
        profile = detector.get_profile(species)
        
        # Colors based on risk
        colors = {
            1: (0, 255, 0),      # Green
            2: (0, 165, 255),    # Orange
            3: (0, 0, 255)       # Red
        }
        color = colors.get(risk_level, (255, 255, 255))
        
        x1, y1, x2, y2 = bbox
        
        # Draw box
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
        
        # Label
        label = f"{profile['emoji']} {species.upper()} {confidence:.0%}"
        if "coco_species" in detection:
            label = f"{profile['emoji']} {detection['coco_species'].upper()} {confidence:.0%}"
        
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        
        # Background
        cv2.rectangle(frame, (x1, y1 - th - 10), (x1 + tw, y1), color, -1)
        
        # Text
        cv2.putText(frame, label, (x1, y1 - 5),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Risk level
        risk_text = f"RISK: {risk_level}/3"
        cv2.putText(frame, risk_text, (x1, y2 + 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        return frame
    
    @staticmethod
    def draw_dashboard(frame, metrics):
        """Draw system info overlay."""
        h, w = frame.shape[:2]
        
        # Semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 100), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title
        cv2.putText(frame, "GRIDSHIELD AI - LIVE CAMERA DETECTION", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Metrics
        cv2.putText(frame, f"Detections: {metrics['detections']} | Deterrents: {metrics['deterrents']}", 
                   (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        if metrics['species']:
            species_text = f"Species: {', '.join(metrics['species'])}"
            cv2.putText(frame, species_text, (10, 85),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Instructions
        cv2.putText(frame, "Press 'Q' to quit | Show animal to camera", 
                   (w - 400, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        return frame

# ============================================================================
# MAIN SYSTEM
# ============================================================================

class GridShieldAI:
    """Main system with REAL camera detection."""
    
    def __init__(self):
        self.sound_system = SoundSystem()
        self.detector = RealAnimalDetector()
        self.risk_assessor = RiskAssessor()
        self.visualizer = Visualizer()
        
        self.metrics = {
            "detections": 0,
            "deterrents": 0,
            "species": set(),
            "last_deterrence": 0
        }
        
        self.cap = None
    
    def initialize_camera(self):
        """Open webcam."""
        print("\n📷 Initializing camera...")
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            print("❌ Could not open camera!")
            return False
        
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        print("✅ Camera ready!")
        return True
    
    def run(self):
        """Main loop with real camera."""
        if not self.initialize_camera():
            print("\n❌ Cannot run without camera")
            return
        
        print("\n" + "="*80)
        print("🛡️  GRIDSHIELD AI - LIVE CAMERA MODE")
        print("="*80)
        print("✅ System active and monitoring your camera")
        print("📸 Point your camera at animals (pets, pictures, stuffed animals)")
        print("🔊 Deterrent sounds will play when animals are detected!")
        print("❌ Press 'Q' to quit")
        print("="*80 + "\n")
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    break
                
                # Flip for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Detect animals
                detections = self.detector.detect_from_frame(frame)
                
                # Process each detection
                for detection in detections:
                    self.metrics["detections"] += 1
                    self.metrics["species"].add(detection["species"])
                    
                    # Calculate risk
                    risk_level = self.risk_assessor.assess_risk(detection, frame.shape)
                    
                    # Draw on frame
                    frame = self.visualizer.draw_detection(frame, detection)
                    
                    # Play deterrent if needed
                    current_time = time.time()
                    if risk_level >= 2 and (current_time - self.metrics["last_deterrence"]) > 5:
                        species = detection["species"]
                        volume = {1: 0.5, 2: 0.8, 3: 1.0}[risk_level]
                        
                        print(f"\n🚨 DETERRENT ACTIVATED: {species.upper()} (Risk {risk_level}/3)")
                        self.sound_system.play_sound(species, volume)
                        
                        self.metrics["deterrents"] += 1
                        self.metrics["last_deterrence"] = current_time
                
                # Draw dashboard
                frame = self.visualizer.draw_dashboard(frame, {
                    "detections": self.metrics["detections"],
                    "deterrents": self.metrics["deterrents"],
                    "species": list(self.metrics["species"])
                })
                
                # Show frame
                cv2.imshow("GridShield AI - Live Detection", frame)
                
                # Check for quit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        
        except KeyboardInterrupt:
            print("\n⚠️  Interrupted by user")
        
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources."""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        
        print("\n" + "="*80)
        print("📊 FINAL STATS")
        print("="*80)
        print(f"Total Detections: {self.metrics['detections']}")
        print(f"Deterrents Played: {self.metrics['deterrents']}")
        print(f"Species Detected: {', '.join(self.metrics['species']) if self.metrics['species'] else 'None'}")
        print("="*80)
        print("🛡️  GridShield AI - Session Complete")
        print("="*80 + "\n")

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    print("\n" + "█"*80)
    print(" " * 20 + "🎥 GRIDSHIELD AI - REAL CAMERA DETECTION MODE")
    print(" " * 25 + "Richland High School, Prosper, TX")
    print("█"*80)
    
    print("\n📸 SETUP INSTRUCTIONS:")
    print("   1. Make sure your webcam is connected and working")
    print("   2. Point camera at animals (pets, pictures, stuffed animals work!)")
    print("   3. System will detect cats, dogs, birds, and map them to species")
    print("   4. Realistic deterrent sounds will play automatically")
    print("\n💡 DETECTION MAPPING:")
    print("   • Cats → Treated as squirrels (climbers)")
    print("   • Dogs → Treated as raccoons (medium threat)")
    print("   • Birds → Birds (nesting threat)")
    print("   • Large animals → Deer (ground threat)")
    
    print("\n🔊 Turn up your volume to hear the deterrent sounds!")
    
    input("\n▶ Press Enter to start live detection...")
    
    try:
        gridshield = GridShieldAI()
        gridshield.run()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
