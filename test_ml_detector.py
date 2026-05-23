"""
Standalone test script for the ML Anomaly Detector.
Run directly with: python test_ml_detector.py
Or via docker: docker compose up client  (which triggers this test)
"""

import time
import logging
import random

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

try:
    from aurora_shield.ml_anomaly_detector import TrafficAnomalyDetector
except ImportError:
    import sys
    sys.path.insert(0, '/app')
    from aurora_shield.ml_anomaly_detector import TrafficAnomalyDetector

def generate_benign_traffic(count=50):
    """Generate realistic benign traffic data."""
    data = []
    for _ in range(count):
        data.append({
            'requests_per_minute': random.uniform(50, 200),
            'unique_ips': random.randint(10, 50),
            'avg_payload_size': random.uniform(500, 1500),
            'error_rate': random.uniform(0.0, 0.02)
        })
    return data

def generate_attack_traffic(count=10):
    """Generate attack traffic with high request rates and errors."""
    data = []
    for _ in range(count):
        data.append({
            'requests_per_minute': random.uniform(1000, 5000),
            'unique_ips': random.randint(300, 1000),
            'avg_payload_size': random.uniform(100, 300),
            'error_rate': random.uniform(0.1, 0.5)
        })
    return data

def main():
    logger.info("=" * 60)
    logger.info("Aurora Shield ML Anomaly Detector Test")
    logger.info("=" * 60)

    # Initialize detector with default config
    config = {
        'contamination': 0.15,
        'n_estimators': 100,
        'window_seconds': 10,
        'min_training_samples': 20
    }
    detector = TrafficAnomalyDetector(config)

    # --- Phase 1: Train on benign data ---
    logger.info("\n[Phase 1] Training on benign traffic (50 samples)...")
    benign = generate_benign_traffic(50)
    for sample in benign:
        detector.predict(sample)  # Buffer until training triggers at 20+ samples

    # Force train if not auto-triggered
    if not detector._model_ready:
        logger.info("Triggering manual training...")
        detector.train(benign)

    # --- Phase 2: Test on benign data ---
    logger.info("\n[Phase 2] Testing on MORE benign traffic...")
    benign_results = []
    for sample in generate_benign_traffic(10):
        is_anomaly, score = detector.predict(sample)
        benign_results.append((is_anomaly, score))
        status = "ANOMALY" if is_anomaly else "normal"
        logger.info(f"  -> {status} (score: {score:.4f})")

    # --- Phase 3: Test on attack data ---
    logger.info("\n[Phase 3] Testing on ATTACK traffic...")
    attack_results = []
    for sample in generate_attack_traffic(10):
        is_anomaly, score = detector.predict(sample)
        attack_results.append((is_anomaly, score))
        status = "ANOMALY" if is_anomaly else "normal"
        logger.info(f"  -> {status} (score: {score:.4f})")

    # --- Phase 4: Summary ---
    benign_anomalies = sum(1 for r, _ in benign_results if r)
    attack_anomalies = sum(1 for r, _ in attack_results if r)

    logger.info("\n" + "=" * 60)
    logger.info("RESULTS SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Benign samples flagged as anomaly: {benign_anomalies}/10")
    logger.info(f"Attack samples flagged as anomaly:  {attack_anomalies}/10")
    logger.info(f"Model Ready: {detector._model_ready}")
    logger.info(f"Total Checks: {detector.total_checks}")
    logger.info(f"Anomalies Detected: {detector.anomalies_detected}")
    logger.info("=" * 60)

    # Real-time simulation
    logger.info("\n[Phase 4] Real-time simulation (10 seconds)...")
    for i in range(10):
        # Mix of benign and attack
        if i % 3 == 0:
            sample = generate_attack_traffic(1)[0]
        else:
            sample = generate_benign_traffic(1)[0]

        is_anomaly, score = detector.predict(sample)
        status = "ANOMALY" if is_anomaly else "normal"
        logger.info(f"  [{i+1}/10] {status} (score: {score:.4f})")
        time.sleep(1)

    logger.info("\nTest complete!")

if __name__ == '__main__':
    main()
