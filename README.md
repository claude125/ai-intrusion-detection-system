<div align="center">

![header](https://capsule-render.vercel.app/api?type=waving&color=0:030712,50:1a0a2e,100:a855f7&height=200&section=header&text=AI%20Intrusion%20Detection%20System&fontSize=40&fontColor=ffffff&fontAlignY=38&desc=Machine%20Learning-Powered%20Network%20Threat%20Classification&descSize=15&descAlignY=58&animation=fadeIn)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=14&pause=1500&color=A855F7&center=true&vCenter=true&width=750&height=40&lines=🧠+ML-Powered+Network+Traffic+Classification;🔍+Detect+Port+Scans%2C+DoS%2C+%26+Intrusion+Attempts;📡+Normal+vs+Malicious+Traffic+Analysis;⚡+Scikit-learn+Trained+on+Real+Network+Datasets;🛡️+Lightweight+CLI+Security+Tool+for+Engineers)](https://git.io/typing-svg)

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![ML](https://img.shields.io/badge/Machine_Learning-Classification-a855f7?style=for-the-badge&logoColor=white)
![Security](https://img.shields.io/badge/Cybersecurity-IDS-9FEF00?style=for-the-badge&logo=hackthebox&logoColor=black)
![Network](https://img.shields.io/badge/Network-Traffic_Analysis-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white)
![SIEM](https://img.shields.io/badge/SIEM-Ready-660066?style=for-the-badge&logoColor=white)

</div>

---

## 🧠 What Is This?

Traditional rule-based intrusion detection systems miss what they haven't seen before. **Machine learning doesn't.**

This AI-powered IDS analyzes network traffic features and classifies connections as **normal or malicious** using trained ML models — catching port scans, DoS attempts, and intrusion patterns that static rules would let through.

Built for **security engineers and network defenders** who want an intelligent, trainable first line of detection.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📡 **Traffic Analysis** | Parses and analyzes network connection feature vectors |
| 🤖 **ML Classification** | Trained model distinguishes normal vs attack traffic |
| 🎯 **Attack Type Detection** | Identifies specific attack categories (port scan, DoS, probe) |
| 🔴 **Risk Scoring** | Assigns Low / Medium / High / Critical risk levels |
| 📊 **Detection Report** | Clean terminal output with per-connection analysis |
| ⚡ **Lightweight CLI** | Fast inference — no GPU required |

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/claude125/ai-intrusion-detection-system.git
cd ai-intrusion-detection-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the detection system
python intrusion_detection.py
```

---

## 🔬 How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│               AI INTRUSION DETECTION PIPELINE                   │
├───────────────┬─────────────────┬──────────────┬────────────────┤
│  DATA INPUT   │  PREPROCESSING  │  ML MODEL    │  OUTPUT        │
│               │                 │              │                │
│ 📄 dataset.csv│ Feature scaling │ Scikit-learn │ 🟢 Normal      │
│               │ Normalization   │ Classifier   │ 🔴 Malicious   │
│ 📡 Network    │ Encoding        │              │                │
│   Traffic     │ Feature extract │ Trained on   │ Attack Type    │
│   Features    │                 │ NSL-KDD /    │ Risk Level     │
│               │                 │ CICIDS data  │ Confidence %   │
└───────────────┴─────────────────┴──────────────┴────────────────┘
```

**ML Pipeline:**
```python
Raw Traffic → Feature Extraction → Normalization
                                        ↓
                              Trained Classifier
                           (Random Forest / SVM / KNN)
                                        ↓
                    Normal ──────────────────────── Malicious
                                                        ↓
                                          Attack Type + Risk Score
```

---

## 📊 Example Output

```
╔════════════════════════════════════════════════════════════════╗
║           AI INTRUSION DETECTION SYSTEM  v1.0                 ║
║           Analysis started: 2025-03-13  15:12:44  UTC+2       ║
╠════════════════════════════════════════════════════════════════╣
║  📄 Dataset     : dataset.csv                                 ║
║  📦 Connections : 1,248  analyzed                             ║
║  🤖 Model       : Random Forest  (accuracy: 97.3%)            ║
╠════════════════════════════════════════════════════════════════╣
║  🔍 DETECTION RESULTS                                         ║
║                                                               ║
║  ID     Status       Attack Type          Risk       Conf.    ║
║  ────────────────────────────────────────────────────────     ║
║  #0042  🔴 MALICIOUS  Port Scan            HIGH       94.1%   ║
║  #0087  🔴 MALICIOUS  DoS / Flood          CRITICAL   98.7%   ║
║  #0103  🟢 NORMAL     —                    NONE       99.2%   ║
║  #0211  🟡 SUSPICIOUS Probe / Recon        MEDIUM     76.3%   ║
║  #0304  🔴 MALICIOUS  Brute-Force SSH      HIGH       91.8%   ║
║  #0419  🟢 NORMAL     —                    NONE       97.5%   ║
╠════════════════════════════════════════════════════════════════╣
║  🚨 THREAT SUMMARY                                            ║
║                                                               ║
║  Normal connections    :  891  (71.4%)                        ║
║  Suspicious            :   94  ( 7.5%)                        ║
║  Malicious / Attacks   :  263  (21.1%)                        ║
║                                                               ║
║  Critical threats      :   12                                 ║
║  Most common attack    :  Port Scan  (38.4% of attacks)       ║
║  Recommended action    :  Review flagged IPs + update rules   ║
╚════════════════════════════════════════════════════════════════╝
```

---

## 🧰 Tech Stack

```
Python 3.x          — Core language
scikit-learn        — ML model training & inference (RF / SVM / KNN)
pandas              — Dataset loading & feature manipulation
numpy               — Numerical processing
joblib              — Model serialization & fast loading
```

---

## ⚙️ Configuration

```python
# Tune in intrusion_detection.py

MODEL_TYPE   = "random_forest"   # Options: random_forest | svm | knn
DATASET      = "dataset.csv"
THRESHOLD    = 0.70              # Min confidence to flag as malicious

ATTACK_LABELS = {
    "normal"   : "🟢 NORMAL",
    "portscan" : "🔴 Port Scan",
    "dos"      : "🔴 DoS / Flood",
    "probe"    : "🟡 Probe / Recon",
    "r2l"      : "🔴 Remote-to-Local",
    "u2r"      : "🔴 User-to-Root",
}
```

---

## 📁 Project Structure

```
ai-intrusion-detection-system/
│
├── 📄 intrusion_detection.py   # Main detection engine
├── 📄 dataset.csv              # Network traffic training data
├── 📄 requirements.txt         # Python dependencies
└── 📄 README.md
```

---

## 🌍 Who Is This For?

`🔐 Security Engineers` &nbsp; `🖥️ Network Defenders` &nbsp; `☁️ Cloud Security Teams` &nbsp; `🎓 ML + Security Researchers` &nbsp; `🏢 SOC Analysts`

---

## 🚀 Roadmap

```python
roadmap = [
    "📡 Real-time packet capture with Scapy / pyshark",
    "🧠 Deep learning model (LSTM for sequence attacks)",
    "📊 Web dashboard for live threat visualization",
    "🔗 SIEM integration (Splunk / ELK Stack / Wazuh)",
    "🌍 GeoIP mapping of attacking source IPs",
    "🤖 Auto-update model with new attack signatures",
    "🐳 Docker container for portable deployment",
]
```

---

## 👤 Author

<div align="center">

**Claude Dusengimana**
*Senior Network & Security Engineer | IoT Researcher*
📍 Kigali, Rwanda

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/dusengimana-claude)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-161b22?style=for-the-badge&logo=github&logoColor=white)](https://github.com/claude125)
[![Gmail](https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:dusenge125@gmail.com)

</div>

---

<div align="center">

![footer](https://capsule-render.vercel.app/api?type=waving&color=0:a855f7,50:1a0a2e,100:030712&height=100&section=footer&text=Let+the+machine+watch+the+network.&fontSize=14&fontColor=ffffff&fontAlignY=65&animation=fadeIn)

*⭐ Star this repo if AI caught what rules missed.*

</div>
