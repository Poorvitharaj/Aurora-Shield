"""
ML-based anomaly detection engine for Aurora Shield.
Uses IsolationForest to detect sophisticated DDoS patterns.
"""

import time
import logging
from collections import deque, defaultdict
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple, Union
import numpy as np

from aurora_shield.config.default_config import DEFAULT_CONFIG

try:
    from sklearn.ensemble import IsolationForest
except ImportError:
    IsolationForest = None

logger = logging.getLogger(__name__)


@dataclass
class TrafficSnapshot:
    """Represents a single traffic observation window."""
    requests_per_minute: float
    unique_ips: int
    avg_payload_size: float
    error_rate: float = 0.0
    timestamp: float = 0.0


class TrafficAnomalyDetector:
    """
    ML-based anomaly detector for DDoS traffic patterns.
    Uses IsolationForest to identify sophisticated attacks that
    evade simple rate-based detection.
    """

    def __init__(self, config: Optional[Dict] = None) -> None:
        """
        Initialize the ML anomaly detector.

        Args:
            config: Dict with optional keys:
                - contamination: Expected fraction of anomalies (default: 0.05)
                - n_estimators: Number of trees in IsolationForest (default: 100)
                - max_samples: Number of samples to train on (default: 'auto')
                - window_seconds: Traffic aggregation window (default: 10)
                - min_training_samples: Min samples before prediction (default: 20)
                - warmup_minutes: Minutes of data to mark as benign (default: 5)
        """
        self.config = config or {}
        self._validate_config()

        self.contamination = self.config.get('contamination', 0.05)
        self.n_estimators = self.config.get('n_estimators', 100)
        self.max_samples = self.config.get('max_samples', 'auto')
        self.window_seconds = self.config.get('window_seconds', 10)
        self.min_training_samples = self.config.get('min_training_samples', 20)
        self.warmup_minutes = self.config.get('warmup_minutes', 5)

        self.model: Optional[IsolationForest] = None
        self._model_ready = False
        self._training_buffer: List[TrafficSnapshot] = []
        self._historical_data: deque = deque(maxlen=10000)
        self._last_trained = 0.0
        self._train_interval = self.config.get('train_interval_seconds', 300)
        self._lock = False  # Simple lock for thread safety

        # Traffic aggregation window
        self._current_window: deque = deque()
        self._window_start = time.time()

        # Statistics
        self.total_checks = 0
        self.anomalies_detected = 0

        if IsolationForest is None:
            logger.warning("scikit-learn not installed. ML anomaly detection disabled.")

        logger.info(
            f"TrafficAnomalyDetector initialized (contamination={self.contamination}, "
            f"window={self.window_seconds}s, min_training={self.min_training_samples})"
        )

    def _validate_config(self) -> None:
        """Validate and sanitize configuration values."""
        valid_keys = {
            'contamination', 'n_estimators', 'max_samples', 'window_seconds',
            'min_training_samples', 'warmup_minutes', 'train_interval_seconds'
        }
        for key in self.config:
            if key not in valid_keys:
                logger.warning(f"Unknown config key: {key}")

    def _feature_vector(self, snapshot: TrafficSnapshot) -> np.ndarray:
        """Convert a TrafficSnapshot into a feature vector for the model."""
        return np.array([
            snapshot.requests_per_minute,
            snapshot.unique_ips,
            snapshot.avg_payload_size,
            snapshot.error_rate,
        ]).reshape(1, -1)

    def _buffer_to_features(self, buffer: List[TrafficSnapshot]) -> np.ndarray:
        """Convert a list of TrafficSnapshots into a feature matrix."""
        if not buffer:
            return np.empty((0, 4))
        return np.array([
            [s.requests_per_minute, s.unique_ips, s.avg_payload_size, s.error_rate]
            for s in buffer
        ])

    def train(self, data: Union[List[TrafficSnapshot], List[List[float]], np.ndarray]) -> bool:
        """
        Train or retrain the IsolationForest model on historical traffic data.

        Args:
            data:
                - List[TrafficSnapshot]
                - List of raw feature vectors [[rpm, unique_ips, avg_payload, error_rate], ...]
                - numpy.ndarray of shape (n_samples, 4)

        Returns:
            True if training succeeded, False otherwise.
        """
        if IsolationForest is None:
            logger.error("Cannot train: scikit-learn not installed.")
            return False

        if len(data) < self.min_training_samples:
            logger.warning(
                f"Training data has {len(data)} samples, "
                f"needs at least {self.min_training_samples}. Skipping training."
            )
            return False

        try:
            if isinstance(data, list) and len(data) > 0 and isinstance(data[0], TrafficSnapshot):
                X = self._buffer_to_features(data)
            elif isinstance(data, list):
                X = np.array(data)
            else:
                X = data

            if X.ndim != 2 or X.shape[1] != 4:
                raise ValueError(f"Training data must have shape (n_samples, 4), got {X.shape}")

            self.model = IsolationForest(
                n_estimators=self.n_estimators,
                contamination=self.contamination,
                max_samples=self.max_samples,
                random_state=42,
                n_jobs=-1  # Use all CPU cores
            )
            self.model.fit(X)
            self._model_ready = True
            self._last_trained = time.time()
            self._training_buffer.clear()
            self._historical_data.extend([TrafficSnapshot(*row, timestamp=time.time()) for row in X])

            logger.info(
                f"Model trained on {len(X)} samples. "
                f"Expected anomalies: ~{int(self.contamination * 100)}%"
            )
            return True

        except Exception as e:
            logger.error(f"Training failed: {e}", exc_info=True)
            return False

    def predict(self, traffic_features: Dict[str, float]) -> Tuple[bool, float]:
        """
        Predict whether the current traffic window is anomalous.

        Args:
            traffic_features: Dict with keys:
                - requests_per_minute (float)
                - unique_ips (int)
                - avg_payload_size (float)
                - error_rate (float, optional)

        Returns:
            Tuple of (is_anomaly: bool, anomaly_score: float)
            - is_anomaly: True if the traffic is flagged as anomalous
            - anomaly_score: Raw anomaly score (lower = more anomalous for IsolationForest)
        """
        self.total_checks += 1

        snapshot = TrafficSnapshot(
            requests_per_minute=float(traffic_features.get('requests_per_minute', 0)),
            unique_ips=int(traffic_features.get('unique_ips', 0)),
            avg_payload_size=float(traffic_features.get('avg_payload_size', 0)),
            error_rate=float(traffic_features.get('error_rate', 0.0)),
            timestamp=time.time()
        )

        # If model is not ready, collect data and return benign
        if not self._model_ready or self.model is None:
            self._training_buffer.append(snapshot)
            if len(self._training_buffer) >= self.min_training_samples:
                # Auto-trigger training once we have enough data
                self.train(self._training_buffer)
            return False, 0.5

        try:
            X = self._feature_vector(snapshot)
            # IsolationForest predict: 1 = normal, -1 = anomaly
            prediction = self.model.predict(X)[0]
            # decision_function: positive = normal, negative = anomaly
            score = self.model.decision_function(X)[0]

            is_anomaly = bool(prediction == -1)
            if is_anomaly:
                self.anomalies_detected += 1
                logger.warning(
                    f"Anomaly detected! Score={score:.4f}, "
                    f"features={traffic_features}"
                )
            self._last_score = float(score)
            return is_anomaly, float(score)

        except Exception as e:
            logger.error(f"Prediction failed: {e}", exc_info=True)
            return False, 0.5

    def add_to_window(self, request_data: Dict) -> Optional[Dict]:
        """
        Add a single request to the current sliding window.
        When the window expires, compute aggregated features and return them.

        Args:
            request_data: Dict with keys like 'ip', 'timestamp', 'payload_size', 'status_code'

        Returns:
            Aggregated features dict when window expires, or None.
        """
        now = time.time()
        ip = request_data.get('ip', 'unknown')
        payload_size = request_data.get('payload_size', 0)
        status_code = request_data.get('status_code', 200)

        self._current_window.append({
            'ip': ip,
            'timestamp': now,
            'payload_size': payload_size,
            'status_code': status_code
        })

        # Remove stale entries
        cutoff = now - self.window_seconds
        while self._current_window and self._current_window[0]['timestamp'] < cutoff:
            self._current_window.popleft()

        # If window is fresh (just started), return None
        if not hasattr(self, '_last_window_time'):
            self._last_window_time = now
            return None

        # Emit aggregated features every window_seconds
        if now - self._last_window_time >= self.window_seconds:
            self._last_window_time = now
            return self._aggregate_window()

        return None

    def _aggregate_window(self) -> Dict[str, float]:
        """Compute traffic features from the current window."""
        if not self._current_window:
            return {
                'requests_per_minute': 0.0,
                'unique_ips': 0,
                'avg_payload_size': 0.0,
                'error_rate': 0.0
            }

        total_requests = len(self._current_window)
        unique_ips = len({r['ip'] for r in self._current_window})
        avg_payload = sum(r['payload_size'] for r in self._current_window) / total_requests
        errors = sum(1 for r in self._current_window if r['status_code'] >= 400)
        error_rate = errors / total_requests if total_requests > 0 else 0.0

        # Scale to requests per minute
        rpm = total_requests * (60.0 / self.window_seconds)

        return {
            'requests_per_minute': rpm,
            'unique_ips': unique_ips,
            'avg_payload_size': avg_payload,
            'error_rate': error_rate
        }

    def get_statistics(self) -> Dict:
        """Return current detector statistics for monitoring."""
        uptime = time.time() - getattr(self, '_window_start', time.time())
        return {
            'model_ready': self._model_ready,
            'total_checks': self.total_checks,
            'anomalies_detected': self.anomalies_detected,
            'training_buffer_size': len(self._training_buffer),
            'historical_data_size': len(self._historical_data),
            'uptime_seconds': int(uptime),
            'anomaly_score': getattr(self, '_last_score', 0.5),
            'config': {
                'contamination': self.contamination,
                'window_seconds': self.window_seconds,
                'min_training_samples': self.min_training_samples
            }
        }

    def reset(self) -> None:
        """Reset the detector state."""
        self._training_buffer.clear()
        self._historical_data.clear()
        self._current_window.clear()
        self.model = None
        self._model_ready = False
        self.total_checks = 0
        self.anomalies_detected = 0
        logger.info("TrafficAnomalyDetector reset.")
