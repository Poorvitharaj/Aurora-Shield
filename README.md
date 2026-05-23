# 🛡️ Aurora Shield - INFOTHON 5.0

[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](https://docker.com)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

> **Real-World DDoS Protection Framework with Docker Simulation**

Aurora Shield demonstrates enterprise-level DDoS protection through complete Docker environment simulation. Built for INFOTHON 5.0, it replicates production deployment patterns locally without cloud costs.

## ✨ What's New

- 🤖 **ML Anomaly Detection** – Sophisticated attack detection powered by Isolation Forest algorithm
- 🎨 **Professional Web Dashboard** – Real-time monitoring with modern purple theme
- 🧪 **Integrated Test Cases** – Run tests directly from the web dashboard
- 🐳 **Production Docker Stack** – Complete instrumentation with ELK, Prometheus, and Grafana

---

## 🌍 Real-World Simulation

### 🏢 Production Architecture Replicated

```
[Client] → [Aurora Shield Gateway] → [Nginx Load Balancer] → [Protected Web App] 
                      ↓
            [Redis (Caching Layer)]
                      ↓
[Prometheus] ← [Aurora Shield Gateway] → [Elasticsearch]
                      ↓
            [Grafana]   [Kibana]
```

### 🐳 Local Docker Environment

| Service | Port | Purpose |
|---------|------|---------|
| **Aurora Shield Gateway** | 8080 | Main protection engine & web dashboard |
| **Protected Web App** | 80 | Application being secured |
| **Load Balancer** | 8090 | Traffic distribution with UI |
| **Kibana** | 5601 | Log analysis & visualization |
| **Grafana** | 3000 | Metrics visualization |
| **Prometheus** | 9091 | Metrics collection (updated port) |
| **Elasticsearch** | 9200 | Log storage & search |
| **Redis** | 6379 | Caching layer |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+ installed *(for local development)*
- Docker Desktop installed *(for full simulation)*
- 8GB+ RAM available
- Ports 80, 3000, 5601, 8080, 8090, 9091, 9200 free

### ⚡ Option 1: Local Installation

```bash
# Clone repository
git clone https://github.com/Anorak001/Aurora-Shield.git
cd Aurora-Shield

# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate
# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Start the dashboard
python main.py
```

**Access dashboard at:** `http://localhost:8080`
- **Username:** `admin`
- **Password:** `admin123`

### 🐳 Option 2: Full Docker Simulation

```bash
# Clone repository
git clone https://github.com/Anorak001/Aurora-Shield.git
cd Aurora-Shield

# Run setup script (recommended)
# Linux/Mac:
chmod +x docker/setup.sh && ./docker/setup.sh

# Windows:
# docker\setup.bat

# Or start manually
docker-compose up -d
```

### 📊 Access Points

Once running, all services are available at:

| Service | URL | Credentials |
|---------|-----|-------------|
| **Aurora Shield Dashboard** | http://localhost:8080 | admin / admin123 |
| **Protected Web App** | http://localhost:80 | - |
| **Load Balancer UI** | http://localhost:8090 | - |
| **Kibana (Logs)** | http://localhost:5601 | - |
| **Grafana (Metrics)** | http://localhost:3000 | admin / admin |
| **Prometheus** | http://localhost:9091 | - |

---

## 🏗️ Architecture

### System Components

```
Aurora Shield/
├── aurora_shield/
│   ├── core/               # Anomaly detection engines (Rule-based + ML)
│   ├── mitigation/         # Rate limiting, IP reputation, challenges
│   ├── auto_recovery/      # Failover and auto-scaling
│   ├── attack_sim/         # Attack simulation tools
│   ├── dashboard/          # Web dashboard (Flask + Real-time charts)
│   ├── gateway/            # Edge protection gateway
│   ├── ml_anomaly_detector.py    # ML anomaly detection (Isolation Forest)
│   ├── ml_integration_example.py # ML usage examples
│   └── shield_manager.py   # Main coordinator
├── docker/                 # Docker configs, scripts & templates
├── dashboards/             # Kibana & Grafana dashboard exports
├── examples/               # Python usage examples
├── tests/                  # Test suite (functional + unit)
├── main.py                 # Entry point for local development
└── docker-compose.yml      # Full stack orchestration
```

---

## 🔍 Features

### 1. Real-Time Detection
- **Rule-Based Anomaly Detection:** Monitors traffic patterns and identifies DDoS attacks in real-time
- **ML Anomaly Detection:** Uses Isolation Forest to catch sophisticated low-and-slow attacks
- **Statistical Analysis:** Reduces false positives using advanced pattern recognition
- **Multi-Layer Protection:** IP reputation, rate limiting, and behavioral analysis

### 2. Intelligent Mitigation
- **Rate Limiting:** Token bucket algorithm for fair request throttling
- **IP Reputation System:** Dynamic scoring and automatic blacklisting
- **Challenge-Response:** Proof-of-work verification for suspicious clients
- **Adaptive Thresholds:** Protection adjusts based on threat severity

### 3. Monitoring & Analytics Dashboard
- **Real-time Metrics:** Live updates of protection status
- **Attack Visualization:** Visual representation of attacks with severity indicators
- **IP Management:** View and manage blocked/whitelisted IPs
- **Integrated Test Cases:** Run functional tests directly from the dashboard
- **Control Panel:** Manual controls for testing and management

---

## 🧪 Testing

### Running Tests from the Web Dashboard

The web dashboard includes a **Test Cases** page where you can run tests directly:

1. Open the dashboard at `http://localhost:8080`
2. Navigate to **Test Cases** in the sidebar
3. Click **Run All Tests** to execute the full suite
4. Results are displayed in real-time with pass/fail status

### Running Tests via Command Line

```bash
# Run the traffic flow test
python test_traffic_flow.py

# Run dashboard tests
python test_dashboard.py

# Run ML anomaly detection tests
python test_ml_detector.py
```

### Attack Simulation

```bash
# Via web dashboard
# 1. Log in to http://localhost:8080
# 2. Go to "Attack Simulation"
# 3. Select attack type and start

# Via API
# HTTP Flood
curl -X POST http://localhost:8080/api/dashboard/simulate \
  -H "Content-Type: application/json" \
  -d '{"type": "http_flood"}'

# Distributed Attack
curl -X POST http://localhost:8080/api/dashboard/simulate \
  -H "Content-Type: application/json" \
  -d '{"type": "distributed"}'

# Slowloris
curl -X POST http://localhost:8080/api/dashboard/simulate \
  -H "Content-Type: application/json" \
  -d '{"type": "slowloris"}'

# Docker-based simulation
docker-compose run --rm client
```

---

## 🤖 ML Anomaly Detection

Aurora Shield now features an advanced ML-based anomaly detection layer powered by **scikit-learn's Isolation Forest**. This handles attacks that may evade traditional rate-based detection.

### How it works
- Collects traffic snapshots (requests per minute, unique IPs, payload size, error rate)
- Trains an Isolation Forest model on normal traffic windows
- Flags traffic windows with an anomaly score above a configurable threshold

### Configuration

```python
from aurora_shield.ml_anomaly_detector import TrafficAnomalyDetector

detector = TrafficAnomalyDetector({
    'contamination': 0.05,      # Expected fraction of anomalies
    'n_estimators': 100,        # Number of trees in IsolationForest
    'window_seconds': 10,       # Traffic aggregation window
    'min_training_samples': 20  # Minimum samples before prediction
})
```

---

## 📖 Usage Examples

### Basic Protection

```python
from aurora_shield.shield_manager import AuroraShieldManager
from aurora_shield.config.default_config import DEFAULT_CONFIG

shield = AuroraShieldManager(DEFAULT_CONFIG)

request_data = {
    'ip': '192.168.1.100',
    'timestamp': time.time(),
    'payload_size': 1024
}

result = shield.process_request(request_data)

if result['allowed']:
    print("Request allowed")
else:
    print(f"Request blocked: {result['reason']}")
```

---

## 🔧 Configuration

Aurora Shield is configured through a Python dictionary. Key sections:

| Section | Key Options | Description |
|---------|-------------|-------------|
| `anomaly_detector` | `request_window`, `rate_threshold` | Rule-based detection |
| `ml_anomaly_detector` | `contamination`, `n_estimators` | ML detection |
| `rate_limiter` | `rate`, `burst` | Token bucket rate limiting |
| `ip_reputation` | `initial_score` | IP scoring system |
| `recovery_manager` | `max_capacity` | Auto-recovery settings |

---

## 📊 Monitoring Integration

### Grafana Dashboard
- Import `dashboards/grafana_dashboard.json`
- URL: `http://localhost:3000`
- Default credentials: `admin` / `admin`

### Kibana (ELK Stack)
- Import `dashboards/kibana_dashboard.json`
- URL: `http://localhost:5601`

### Prometheus Metrics
- Metrics endpoint: `http://localhost:8080/metrics`
- Prometheus UI: `http://localhost:9091`

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with **Flask** for web dashboard components
- Uses **scikit-learn** for ML-based anomaly detection
- **Boto3** integration for cloud operations simulation
- Inspired by modern enterprise DDoS protection solutions

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

---

**Made with ❤️ by the Aurora Shield Team**
