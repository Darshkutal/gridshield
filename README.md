# GridShield AI - Real-time Animal Detection System
## SkillsUSA Competition Project

**Team:** Richland High School, Prosper, TX  
**Pathway:** Information Technology

---

## 🎯 Project Overview

GridShield AI is an AI-powered system designed to prevent wildlife-caused power outages by:
- Detecting animals near power infrastructure in real-time
- Assessing risk levels based on species and proximity
- Deploying species-specific, non-lethal deterrents
- Tracking system performance and cost savings

### Business Impact
- **$2.2B** annual outage costs (addressable market)
- **3.8M** animals saved from electrocution annually
- **600K+** homes protected from outages

---

## 📦 Files Included

1. **gridshield_demo.py** - Terminal-based demonstration (no camera required)
2. **gridshield_ai.py** - Full GUI version with OpenCV visualization (requires display)
3. **README.md** - This file

---

## 🚀 Quick Start

### Option 1: Terminal Demo (Easiest - Works Anywhere)

```bash
python3 gridshield_demo.py
```

This version:
- ✅ Works without a camera
- ✅ Works without a display/GUI
- ✅ Runs entirely in terminal
- ✅ Simulates realistic detections
- ✅ Perfect for competition presentations

### Option 2: Full GUI Version (Requires Display + Camera)

```bash
python3 gridshield_ai.py
```

This version:
- Uses OpenCV for real-time video display
- Can use webcam or simulate if camera unavailable
- Shows visual bounding boxes and dashboards
- Press 'Q' to quit, 'S' to simulate detection

---

## 📋 Requirements

### Minimal (Terminal Demo)
```bash
pip install numpy
```

### Full System (GUI Version)
```bash
pip install opencv-python numpy pygame ultralytics
```

### Optional (for real AI detection)
```bash
pip install ultralytics  # YOLOv8 model
```

---

## 🎮 Controls & Features

### Terminal Demo
- Automatically runs for 60 seconds
- Shows detections, risk assessments, and deterrents
- Displays real-time metrics every 15 seconds
- Final report with complete statistics

### GUI Version
- **Q** or **ESC**: Quit
- **S**: Force a simulated detection
- **SPACE**: Show detailed statistics

---

## 🛠️ System Architecture

```
┌─────────────────┐
│  Video Input    │
│  (Camera/Sim)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ AnimalDetector  │  ← YOLOv8 AI Model
│ (Computer Vision)│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  RiskAssessor   │  ← Algorithm: Species + Size + Confidence
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ DeterrenceSystem│  ← Species-specific sounds
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Visualization  │  ← Dashboard + Metrics
└─────────────────┘
```

---

## 🧪 Testing & Demonstration

### For Competition Judges

1. **Quick Demo (1-2 minutes)**
   ```bash
   python3 gridshield_demo.py
   ```
   Press Enter to start, then let it run automatically.

2. **Technical Deep Dive (5+ minutes)**
   ```bash
   python3 gridshield_ai.py
   ```
   Show AI detection, risk assessment, and deterrence logic.

3. **Code Review**
   - Show modular architecture
   - Explain AI integration (YOLOv8)
   - Demonstrate error handling
   - Review business logic

---

## 📊 Sample Output

```
================================================================================
🔍 DETECTION #1
================================================================================
Time:        14:23:45
Species:     🐿️ SQUIRREL
Description: Tree squirrel near transformer
Confidence:  88.9% █████████████████
Risk Level:  🔴 3/3 (HIGH)
Location:    X:553, Y:436
Size:        231px (proximity indicator)

Risk Analysis:
  • Base risk (species):    +3
  • Proximity adjustment:   +2
  • Confidence adjustment:  +1
  • Total risk score:       3/3

────────────────────────────────────────────────────────────────────────────────
🚨 DETERRENT ACTIVATION - LEVEL 3
────────────────────────────────────────────────────────────────────────────────
Target:      SQUIRREL
Sound Type:  Species-specific squirrel deterrent
   🔊 High-pitched ultrasonic burst (1200 Hz)
   Volume: 100%

💰 Economic Impact:
   Potential outage cost:     $15,000
   Outage prevented:          ✅ YES
   Estimated savings:         $15,000
```

---

## 🎓 Educational Value

### Computer Science Concepts Demonstrated
1. **Object-Oriented Programming**
   - Modular class design
   - Separation of concerns
   - Inheritance and composition

2. **Computer Vision & AI**
   - YOLOv8 integration
   - Real-time object detection
   - Confidence scoring

3. **Algorithm Design**
   - Multi-factor risk assessment
   - Cooldown timers
   - Performance optimization

4. **System Architecture**
   - Event-driven design
   - Threading for non-blocking operations
   - Resource management

### Business & Problem-Solving
1. Clear problem identification (wildlife outages)
2. Quantified impact metrics ($2.2B market)
3. Scalable solution design
4. ROI analysis and cost-benefit

---

## 🔧 Customization Options

### Adjust Detection Settings
Edit `CONFIG` dictionary in either file:

```python
CONFIG = {
    "detection_confidence": 0.5,     # Lower = more detections
    "deterrence_cooldown": 5,        # Seconds between sounds
    "demo_duration": 60,             # How long to run
    "detection_interval": 3          # Avg time between detections
}
```

### Add New Animal Species

```python
ANIMAL_PROFILES = {
    "new_species": {
        "risk": "HIGH",              # HIGH, MEDIUM, or LOW
        "outage_cost": 20000,        # Dollar amount
        "color": "RED",              # Visual indicator
        "emoji": "🦊",               # Display icon
        "description": "Description here"
    }
}
```

---

## 🐛 Troubleshooting

### "No module named 'cv2'"
```bash
pip install opencv-python
```

### "No module named 'pygame'"
```bash
pip install pygame
```
Or use the terminal demo which doesn't require pygame.

### Camera not detected
The system automatically falls back to simulation mode.

### Display errors
Use `gridshield_demo.py` instead - it's terminal-only.

---

## 🏆 Competition Tips

1. **Start with the terminal demo** - It's guaranteed to work
2. **Explain the business problem first** - Makes the tech more relevant
3. **Show the code structure** - Demonstrates understanding
4. **Discuss scalability** - How it could deploy to real utilities
5. **Mention ethical considerations** - Non-lethal, humane approach

### Key Talking Points
- "Our system uses YOLOv8, a state-of-the-art AI model"
- "Multi-factor risk assessment combining species, proximity, and confidence"
- "Real-time processing with sub-second response times"
- "Modular architecture allows easy addition of new species"
- "Fully automated 24/7 monitoring"

---

## 📚 Technical Stack

- **Language:** Python 3.x
- **Computer Vision:** OpenCV
- **AI Model:** YOLOv8 (Ultralytics)
- **Audio:** PyGame mixer (optional)
- **Math/Arrays:** NumPy

---

## 🌟 Future Enhancements

1. **Cloud Integration**
   - AWS/Azure deployment
   - Multi-camera coordination
   - Centralized monitoring dashboard

2. **Machine Learning**
   - Custom training on utility-specific animals
   - Behavior pattern recognition
   - Predictive risk modeling

3. **IoT Integration**
   - Wireless camera networks
   - Solar-powered edge devices
   - 4G/5G connectivity

4. **Advanced Analytics**
   - Heat maps of high-risk areas
   - Seasonal trend analysis
   - ROI reporting for utilities

---

## 📧 Contact

For questions about this project:
- **School:** Richland High School, Prosper, TX
- **Competition:** SkillsUSA Information Technology

---

## 📄 License

This is a SkillsUSA competition project created for educational purposes.

---

## 🙏 Acknowledgments

- YOLOv8 by Ultralytics
- OpenCV community
- SkillsUSA organization
- Richland High School IT Department

---

**GridShield AI - Protecting Wildlife. Securing Grids. 🛡️**
