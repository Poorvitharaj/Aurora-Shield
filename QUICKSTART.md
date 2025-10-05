# Aurora Shield Quick Start Guide

Get Aurora Shield up and running in under 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip package manager
- 100MB free disk space

## Installation

### Option 1: Quick Install

```bash
# Clone the repository
git clone https://github.com/Anorak001/Aurora-Shield.git
cd Aurora-Shield

# Install dependencies
pip install -r requirements.txt

# Run Aurora Shield
python main.py
```

### Option 2: Development Install

```bash
# Clone and install as editable package
git clone https://github.com/Anorak001/Aurora-Shield.git
cd Aurora-Shield
pip install -e .

# Run Aurora Shield
python main.py
```

## First Run

When you run Aurora Shield for the first time:

```bash
python main.py
```

You should see:

```
============================================================
🛡️  Aurora Shield - DDoS Protection Framework
============================================================
Initializing Aurora Shield Manager...
Aurora Shield initialized successfully
Starting Web Dashboard...
✅ Aurora Shield is ready!
📊 Dashboard: http://localhost:8080
🔍 API Stats: http://localhost:8080/api/dashboard/stats

Press Ctrl+C to stop
============================================================
```

## Access the Dashboard

1. Open your browser
2. Navigate to: `http://localhost:8080`
3. You'll see the Aurora Shield Dashboard with real-time monitoring

## Test the Protection

### Using the Dashboard

1. Click "Run Attack Simulation" button
2. Watch as Aurora Shield detects and mitigates the simulated attack
3. Click "Refresh Data" to see updated statistics

### Using Example Scripts

**Basic Protection Test:**
```bash
python examples/basic_protection.py
```

**Attack Simulation Test:**
```bash
python examples/attack_simulation.py
```

## Using Aurora Shield in Your Application

### Method 1: As a Gateway

Use Aurora Shield as a reverse proxy in front of your application:

```python
from aurora_shield.gateway.flask_gateway import FlaskGateway
from aurora_shield.core.anomaly_detector import AnomalyDetector
from aurora_shield.mitigation.rate_limiter import RateLimiter
from aurora_shield.mitigation.ip_reputation import IPReputation
from aurora_shield.mitigation.challenge_response import ChallengeResponse

# Initialize components
detector = AnomalyDetector()
limiter = RateLimiter()
reputation = IPReputation()
challenge = ChallengeResponse()

# Create gateway
gateway = FlaskGateway(detector, limiter, reputation, challenge)

# Run on port 5000
gateway.run(host='0.0.0.0', port=5000)
```

### Method 2: As a Library

Integrate Aurora Shield directly into your code:

```python
from aurora_shield.shield_manager import AuroraShieldManager
from aurora_shield.config import DEFAULT_CONFIG

# Initialize
shield = AuroraShieldManager(DEFAULT_CONFIG)

# In your request handler
request_data = {
    'ip': request.remote_addr,
    'timestamp': time.time()
}

result = shield.process_request(request_data)

if not result['allowed']:
    return f"Access Denied: {result['reason']}", 403
```

## Configuration

### Basic Configuration

Create a custom configuration:

```python
custom_config = {
    'anomaly_detector': {
        'request_window': 30,      # Check last 30 seconds
        'rate_threshold': 50       # Max 50 requests per window
    },
    'rate_limiter': {
        'rate': 20,               # 20 tokens per second
        'burst': 40               # Burst up to 40 requests
    }
}

shield = AuroraShieldManager(custom_config)
```

### Advanced Configuration

Edit `aurora_shield/config/default_config.py` for system-wide defaults.

## Common Use Cases

### 1. Protect a Web API

```python
from flask import Flask, request
from aurora_shield.shield_manager import AuroraShieldManager

app = Flask(__name__)
shield = AuroraShieldManager()

@app.before_request
def check_ddos():
    result = shield.process_request({'ip': request.remote_addr})
    if not result['allowed']:
        return {'error': result['reason']}, 403

@app.route('/api/data')
def get_data():
    return {'data': 'your data here'}
```

### 2. Monitor Traffic

```python
# Get real-time statistics
stats = shield.get_all_stats()

print(f"Monitored IPs: {stats['monitored_ips']}")
print(f"Blocked IPs: {stats['threats_blocked']}")
print(f"Active Servers: {stats['recovery_manager']['current_capacity']}")
```

### 3. Manual IP Management

```python
from aurora_shield.mitigation.ip_reputation import IPReputation

reputation = IPReputation()

# Whitelist trusted IPs
reputation.add_to_whitelist('192.168.1.100')

# Blacklist malicious IPs
reputation.add_to_blacklist('10.0.0.1')

# Check reputation
status = reputation.get_reputation('192.168.1.100')
print(f"Status: {status['status']}, Score: {status['score']}")
```

### 4. Custom Attack Simulation

```python
from aurora_shield.attack_sim.simulator import AttackSimulator

simulator = AttackSimulator()

# Simulate HTTP flood
result = simulator.simulate_http_flood(
    target='myapp.com',
    duration=60,
    requests_per_second=200
)

print(f"Simulated {result['requests_sent']} requests")
```

## Monitoring & Logging

### View Logs

Aurora Shield uses Python's logging module:

```python
import logging

# Set log level
logging.basicConfig(level=logging.DEBUG)

# Or configure specific loggers
logging.getLogger('aurora_shield').setLevel(logging.INFO)
```

### Export Metrics

Access Prometheus metrics:

```bash
curl http://localhost:5000/metrics
```

### API Endpoints

- `GET /health` - Health check
- `GET /api/stats` - Protection statistics
- `POST /api/challenge` - Request verification challenge
- `POST /api/verify` - Verify challenge response
- `GET /metrics` - Prometheus metrics

## Troubleshooting

### Dashboard Won't Start

**Problem:** Port 8080 already in use

**Solution:**
```python
# Change port in config
config = {
    'dashboard': {
        'port': 8090  # Use different port
    }
}
```

### High False Positive Rate

**Problem:** Legitimate users being blocked

**Solution:**
```python
# Increase thresholds
config = {
    'anomaly_detector': {
        'rate_threshold': 200  # More lenient
    },
    'ml_detector': {
        'fp_threshold': 0.5   # Lower = fewer false positives
    }
}
```

### Missing Dependencies

**Problem:** ModuleNotFoundError

**Solution:**
```bash
pip install -r requirements.txt
# or
pip install Flask numpy boto3
```

## Next Steps

1. **Read the Architecture Guide**: `ARCHITECTURE.md`
2. **Explore Examples**: Check the `examples/` directory
3. **Integrate Monitoring**: Set up ELK or Prometheus
4. **Customize Configuration**: Tune for your use case
5. **Deploy to Production**: Use WSGI server (gunicorn, uwsgi)

## Production Deployment

For production use, run with a WSGI server:

```bash
# Install gunicorn
pip install gunicorn

# Run dashboard
gunicorn -w 4 -b 0.0.0.0:8080 'aurora_shield.dashboard.web_dashboard:WebDashboard(shield_manager).app'

# Run gateway
gunicorn -w 4 -b 0.0.0.0:5000 'aurora_shield.gateway.flask_gateway:FlaskGateway(...).app'
```

## Getting Help

- 📖 Read the full README.md
- 🏗️ Check ARCHITECTURE.md for design details
- 🐛 Report issues on GitHub
- 💬 Join discussions in the repository

---

**Happy Protecting! 🛡️**
