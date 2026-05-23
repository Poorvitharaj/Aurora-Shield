"""
Integration example for the ML-based anomaly detector.

This module shows how to integrate TrafficAnomalyDetector into the
Aurora Shield traffic monitoring loop in main.py or any protection layer.
"""

import logging
import time
from typing import Dict, Optional

# Import the ML anomaly detector
from aurora_shield.ml_anomaly_detector import TrafficAnomalyDetector

logger = logging.getLogger(__name__)


class AnomalyDetectionMiddleware:
    """
    Middleware that wraps TrafficAnomalyDetector for easy integration
    into the existing Aurora Shield pipeline.
    """

    def __init__(self, config: Optional[Dict] = None) -> None:
        """
        Initialize the anomaly detection middleware.

        Args:
            config: Configuration dict (see TrafficAnomalyDetector for keys).
        """
        self.detector = TrafficAnomalyDetector(config)
        logger.info("AnomalyDetectionMiddleware initialized.")

    def process_request(self, request_data: Dict) -> Dict:
        """
        Process a single incoming request through the ML anomaly detector.

        Args:
            request_data: Dict with keys like 'ip', 'timestamp', 'payload_size', 'status_code'.

        Returns:
            Dict with keys:
                - 'allowed': bool (True if request is okay, False if anomaly)
                - 'is_anomaly': bool (flag for monitoring)
                - 'anomaly_score': float (raw score)
                - 'reason': str (human-readable explanation)
        """
        # Add request to the sliding window aggregator
        window_features = self.detector.add_to_window(request_data)

        if window_features is not None:
            # Window just ended — perform ML anomaly detection
            is_anomaly, score = self.detector.predict(window_features)
            if is_anomaly:
                return {
                    'allowed': False,
                    'is_anomaly': True,
                    'anomaly_score': score,
                    'reason': 'ML anomaly detected in traffic window'
                }

        # If not enough data or benign, allow the request
        return {
            'allowed': True,
            'is_anomaly': False,
            'anomaly_score': 0.0,
            'reason': 'No anomaly detected'
        }

    def get_stats(self) -> Dict:
        """Return detector statistics."""
        return self.detector.get_statistics()


def example_main_loop_integration():
    """
    EXAMPLE: Show how to integrate the ML anomaly detector into the
    existing Aurora Shield traffic monitoring pipeline.
    """
    from aurora_shield.config.default_config import DEFAULT_CONFIG

    # 1. Instantiate the detector with config
    ml_detector = TrafficAnomalyDetector(DEFAULT_CONFIG.get('ml_anomaly_detector'))

    # 2. Simulate a traffic monitoring loop
    logger.info("Starting traffic monitoring loop with ML anomaly detection...")

    while True:
        try:
            # 3. Collect traffic data (last 10 seconds)
            #    In production, this comes from a queue, WSGI middleware, etc.
            current_traffic = collect_traffic_window(duration_seconds=10)

            # 4. Extract features from the traffic window
            #    Edge case: empty window
            if not current_traffic:
                logger.debug("Empty traffic window, skipping prediction.")
                continue

            features = extract_features(current_traffic)

            # 5. Check for anomalies
            is_anomaly, score = ml_detector.predict(features)

            if is_anomaly:
                logger.warning(f"ANOMALY DETECTED! Score: {score:.4f}")
                # Trigger mitigation: block IPs, scale resources, alert, etc.
                trigger_mitigation(features)
            else:
                logger.debug(f"Traffic normal. Score: {score:.4f}")

            # 6. (Optional) Retrain model periodically with new benign data
            if should_retrain():
                benign_data = get_recent_benign_traffic(minutes=5)
                ml_detector.train(benign_data)

        except KeyboardInterrupt:
            logger.info("Shutting down traffic monitoring.")
            break
        except Exception as e:
            logger.error(f"Error in monitoring loop: {e}", exc_info=True)


def collect_traffic_window(duration_seconds: int = 10) -> list:
    """
    Simulate collecting traffic data for a time window.
    In production, this reads from your request queue, WSGI, etc.
    """
    # Replace with real request collection logic
    # e.g., redis.blpop(), queue.get(), etc.
    return []


def extract_features(traffic_data: list) -> Dict[str, float]:
    """
    Extract features from raw traffic data.

    Expected traffic_data is a list of dicts with keys:
        - 'ip', 'timestamp', 'payload_size', 'status_code'
    """
    if not traffic_data:
        return {
            'requests_per_minute': 0.0,
            'unique_ips': 0,
            'avg_payload_size': 0.0,
            'error_rate': 0.0
        }

    total_requests = len(traffic_data)
    unique_ips = len({req['ip'] for req in traffic_data})
    avg_payload = sum(req.get('payload_size', 0) for req in traffic_data) / total_requests
    errors = sum(1 for req in traffic_data if req.get('status_code', 200) >= 400)
    error_rate = errors / total_requests if total_requests > 0 else 0.0
    rpm = total_requests * (60.0 / 10.0)  # Assuming 10-second windows

    return {
        'requests_per_minute': rpm,
        'unique_ips': unique_ips,
        'avg_payload_size': avg_payload,
        'error_rate': error_rate
    }


def trigger_mitigation(features: Dict[str, float]) -> None:
    """
    Trigger mitigation actions for detected anomalies.
    This is a placeholder — wire up to your existing mitigation system.
    """
    logger.critical(f"Mitigation triggered for features: {features}")


def should_retrain() -> bool:
    """
    Decide whether to retrain the model.
    """
    # In production, check time since last retrain, new data availability, etc.
    return False


def get_recent_benign_traffic(minutes: int = 5) -> list:
    """
    Fetch recent benign traffic data for incremental retraining.
    """
    # Replace with real data source
    return []
