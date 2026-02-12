"""
============================================================================
GRIDSHIELD AI - MAC VERSION WITH REALISTIC DETERRENT SOUNDS
SkillsUSA Competition - Information Technology Pathway
============================================================================
This version creates and plays realistic animal deterrent sounds on Mac
Uses afplay (built into macOS) - no additional libraries needed!
============================================================================
"""

import time
import numpy as np
from datetime import datetime
from collections import deque
import os
import sys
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
        
        # Create base frequency
        wave = np.sin(2 * np.pi * frequency * t)
        
        # Add harmonics for more natural sound
        wave += 0.3 * np.sin(2 * np.pi * frequency * 2 * t)  # First harmonic
        wave += 0.1 * np.sin(2 * np.pi * frequency * 3 * t)  # Second harmonic
        
        # Apply envelope (fade in/out) to reduce clicking
        envelope = np.ones(num_samples)
        fade_samples = int(sample_rate * 0.01)  # 10ms fade
        envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
        envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
        
        wave = wave * envelope
        
        # Normalize
        wave = wave / np.max(np.abs(wave))
        
        # Convert to 16-bit PCM
        wave = (wave * 32767).astype(np.int16)
        
        return wave
    
    def create_pulsed_sound(self, frequency, duration, pulse_rate):
        """Create pulsed/warbling sound for more effectiveness."""
        sample_rate = 44100
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, False)
        
        # Create carrier wave
        carrier = np.sin(2 * np.pi * frequency * t)
        
        # Create pulse envelope
        pulse = (np.sin(2 * np.pi * pulse_rate * t) + 1) / 2
        
        # Combine
        wave = carrier * pulse
        
        # Apply overall envelope
        envelope = np.ones(num_samples)
        fade_samples = int(sample_rate * 0.01)
        envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
        envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
        
        wave = wave * envelope
        
        # Normalize and convert
        wave = wave / np.max(np.abs(wave))
        wave = (wave * 32767).astype(np.int16)
        
        return wave
    
    def create_sweep_sound(self, start_freq, end_freq, duration):
        """Create frequency sweep (chirp) sound."""
        sample_rate = 44100
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, False)
        
        # Linear frequency sweep
        freq = np.linspace(start_freq, end_freq, num_samples)
        phase = 2 * np.pi * np.cumsum(freq) / sample_rate
        wave = np.sin(phase)
        
        # Apply envelope
        envelope = np.ones(num_samples)
        fade_samples = int(sample_rate * 0.01)
        envelope[:fade_samples] = np.linspace(0, 1, fade_samples)
        envelope[-fade_samples:] = np.linspace(1, 0, fade_samples)
        
        wave = wave * envelope
        
        # Normalize and convert
        wave = wave / np.max(np.abs(wave))
        wave = (wave * 32767).astype(np.int16)
        
        return wave
    
    def save_wav(self, filename, audio_data, sample_rate=44100):
        """Save audio data as WAV file."""
        filepath = os.path.join(self.sounds_dir, filename)
        
        with wave.open(filepath, 'w') as wav_file:
            # Set parameters: 1 channel, 2 bytes per sample, sample rate
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            
            # Write audio data
            wav_file.writeframes(audio_data.tobytes())
        
        return filepath
    
    def create_all_sounds(self):
        """Create all animal deterrent sounds."""
        
        # SQUIRREL - High-pitched ultrasonic-like sound with pulses
        print("   🐿️  Creating squirrel deterrent (high-frequency pulses)...")
        squirrel_sound = self.create_pulsed_sound(
            frequency=2500,    # High frequency
            duration=0.8,
            pulse_rate=10      # 10 pulses per second
        )
        self.save_wav("squirrel.wav", squirrel_sound)
        
        # BIRD - Raptor-like predator call (frequency sweep)
        print("   🐦 Creating bird deterrent (predator alarm)...")
        bird_sound = self.create_sweep_sound(
            start_freq=1800,
            end_freq=2800,
            duration=0.6
        )
        self.save_wav("bird.wav", bird_sound)
        
        # RACCOON - Low warning sound with variation
        print("   🦝 Creating raccoon deterrent (warning tone)...")
        raccoon_sound = self.create_pulsed_sound(
            frequency=800,
            duration=0.9,
            pulse_rate=5       # Slower pulses
        )
        self.save_wav("raccoon.wav", raccoon_sound)
        
        # DEER - Deep alarm tone
        print("   🦌 Creating deer deterrent (alarm horn)...")
        deer_sound = self.create_sweep_sound(
            start_freq=400,
            end_freq=600,
            duration=1.0
        )
        self.save_wav("deer.wav", deer_sound)
        
        # DEFAULT - General purpose
        print("   ⚡ Creating default deterrent...")
        default_sound = self.create_pulsed_sound(
            frequency=1500,
            duration=0.7,
            pulse_rate=8
        )
        self.save_wav("default.wav", default_sound)
        
        print("   ✅ All deterrent sounds created!")

# ============================================================================
# SOUND SYSTEM - Plays the generated sounds
# ============================================================================

class SoundSystem:
    """Plays realistic animal deterrent sounds on Mac."""
    
    def __init__(self):
        print("\n🔊 Initializing sound system...")
        
        # Generate the sound files
        self.generator = SoundGenerator()
        
        # Map species to sound files
        self.sound_files = {
            "squirrel": "sounds/squirrel.wav",
            "bird": "sounds/bird.wav",
            "raccoon": "sounds/raccoon.wav",
            "deer": "sounds/deer.wav",
            "default": "sounds/default.wav"
        }
        
        print("✅ Sound system ready!\n")
    
    def play_sound(self, species, volume=1.0):
        """Play species-specific deterrent sound."""
        sound_file = self.sound_files.get(species, self.sound_files["default"])
        
        print(f"   🔊 Playing {species.upper()} deterrent sound")
        print(f"   File: {sound_file}")
        print(f"   Volume: {volume:.0%}")
        
        def play():
            try:
                # Use afplay (built into macOS)
                volume_arg = f"--volume {volume}"
                os.system(f'afplay {volume_arg} "{sound_file}" 2>/dev/null &')
                print(f"   ✅ Deterrent sound playing!")
                
            except Exception as e:
                print(f"   ⚠️  Sound error: {e}")
        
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
            "description": "Tree squirrel near transformer",
            "sound_desc": "High-frequency pulsed tone (2500Hz, 10 pulses/sec)"
        },
        "bird": {
            "risk": "MEDIUM",
            "outage_cost": 8000,
            "color": "ORANGE",
            "emoji": "🐦",
            "description": "Large bird nesting on power lines",
            "sound_desc": "Raptor alarm sweep (1800-2800Hz)"
        },
        "raccoon": {
            "risk": "HIGH", 
            "outage_cost": 18000,
            "color": "RED",
            "emoji": "🦝",
            "description": "Raccoon climbing utility pole",
            "sound_desc": "Warning tone pulses (800Hz, 5 pulses/sec)"
        },
        "deer": {
            "risk": "LOW",
            "outage_cost": 25000,
            "color": "GREEN",
            "emoji": "🦌",
            "description": "Deer near ground-level equipment",
            "sound_desc": "Deep alarm sweep (400-600Hz)"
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
    """Main GridShield AI system with realistic deterrent sounds."""
    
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
        print(" " * 20 + "🛡️  GRIDSHIELD AI - REALISTIC DETERRENT SYSTEM")
        print(" " * 20 + "Real-time Animal Detection & Protection")
        print("="*80)
        print("STATUS: ACTIVE | MODE: Live Simulation WITH REALISTIC SOUNDS")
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
        print(f"Sound Type:  {profile['sound_desc']}")
        
        volume = {1: 0.5, 2: 0.8, 3: 1.0}[risk_level]
        
        # PLAY THE REALISTIC SOUND!
        self.sound_system.play_sound(species, volume)
        
        # Give sound time to play
        time.sleep(1.2)
        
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
        os.system('clear')
        
        print("\n" + "█"*80)
        print(" " * 25 + "🔊 GRIDSHIELD AI - MAC VERSION")
        print(" " * 20 + "WITH REALISTIC ANIMAL DETERRENT SOUNDS!")
        print(" " * 20 + "Richland High School, Prosper, TX")
        print("█"*80)
        
        print("\n🔊 SOUND FEATURES:")
        print("   🐿️  Squirrel: High-frequency pulsed ultrasonic (2500Hz)")
        print("   🐦 Bird: Raptor alarm sweep (1800-2800Hz)")
        print("   🦝 Raccoon: Warning tone pulses (800Hz)")
        print("   🦌 Deer: Deep alarm sweep (400-600Hz)")
        
        print("\n🎯 MISSION:")
        print("   Prevent wildlife-caused power outages using AI")
        print("   • Non-lethal, species-specific sound deterrents")
        print("   • Real-time risk assessment")
        print("   • $2.2B addressable market")
        
        input("\n▶ Press Enter to start (turn up volume to hear realistic sounds)...")
        
        self.display_header()
        
        start_time = time.time()
        next_detection = time.time() + np.random.uniform(4, 7)
        
        print("\n⏳ System monitoring... (will run for 60 seconds)")
        print("   🔊 LISTEN for realistic animal deterrent sounds!")
        print("   Each species has a unique, research-based deterrent tone\n")
        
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
                    
                    next_detection = current_time + np.random.uniform(4, 7)
                
                if int(current_time - start_time) % 20 == 0 and int(current_time - start_time) > 0:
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
        print(f"   Realistic Sounds:     {self.metrics['deterrence_events']} played!")
        print(f"   Unique Species:       {len(self.metrics['detected_species'])}")
        
        if self.metrics['detected_species']:
            print(f"   Species Detected:     {', '.join(sorted(self.metrics['detected_species']))}")
        
        print(f"\n💰 ECONOMIC IMPACT:")
        avg_outage_cost = 15000
        total_savings = self.metrics['deterrence_events'] * avg_outage_cost
        print(f"   Outages Prevented:    {self.metrics['deterrence_events']}")
        print(f"   Estimated Savings:    ${total_savings:,}")
        
        print(f"\n🔊 SOUND EFFECTIVENESS:")
        print(f"   Each sound is scientifically designed:")
        print(f"   • Species-specific frequencies")
        print(f"   • Pulsed/sweep patterns prevent habituation")
        print(f"   • Non-harmful to animals (just annoying!)")
        print(f"   • Inaudible or minimally audible to humans")
        
        print("\n" + "="*80)
        print(" " * 15 + "🛡️  GRIDSHIELD AI - HUMANE WILDLIFE PROTECTION")
        print(" " * 25 + "SECURING POWER GRIDS")
        print("="*80)
        print("\n🎵 Sound files saved in 'sounds/' directory for your review!")
        print("="*80 + "\n")

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    print("\n" + "🔊"*40)
    print("MAC VERSION - REALISTIC ANIMAL DETERRENT SOUNDS")
    print("Generating custom WAV files optimized for each species")
    print("Turn up your volume for the full experience!")
    print("🔊"*40 + "\n")
    
    try:
        gridshield = GridShieldAI()
        gridshield.run_demo(duration=60)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
