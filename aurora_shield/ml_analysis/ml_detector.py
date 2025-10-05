"""
ML-assisted anomaly detection using statistical analysis and pattern recognition.
Uses simple ML techniques to reduce false positives.
"""

import numpy as np
from collections import defaultdict
import logging

logger = logging.getLogger(__name__)


class MLDetector:
    """Machine Learning assisted detector for reducing false positives."""
    
    def __init__(self, config=None):
        """
        Initialize ML detector.
        
        Args:
            config (dict): Configuration for ML parameters
        """
        self.config = config or {}
        self.training_data = []
        self.feature_stats = {}
        self.false_positive_threshold = self.config.get('fp_threshold', 0.7)
        
    def extract_features(self, request_data):
        """
        Extract features from request data for ML analysis.
        
        Args:
            request_data (dict): Request information
            
        Returns:
            dict: Extracted features
        """
        features = {
            'request_rate': request_data.get('count', 0),
            'time_variance': self._calculate_time_variance(request_data.get('timestamps', [])),
            'payload_size': request_data.get('payload_size', 0),
            'unique_endpoints': request_data.get('unique_endpoints', 1)
        }
        return features
    
    def _calculate_time_variance(self, timestamps):
        """Calculate variance in request timing."""
        if len(timestamps) < 2:
            return 0
        intervals = [timestamps[i+1] - timestamps[i] for i in range(len(timestamps)-1)]
        return np.var(intervals) if intervals else 0
    
    def analyze_pattern(self, features):
        """
        Analyze request pattern to determine if it's likely a false positive.
        
        Args:
            features (dict): Extracted features
            
        Returns:
            dict: Analysis result
        """
        # Simple heuristic: legitimate traffic has more variance in timing
        # and accesses multiple endpoints
        legitimacy_score = 0.5
        
        # Check time variance (bots often have very regular timing)
        if features['time_variance'] > 1.0:
            legitimacy_score += 0.2
        
        # Check endpoint diversity (legitimate users browse around)
        if features['unique_endpoints'] > 3:
            legitimacy_score += 0.2
        
        # Check request rate (very high rates are suspicious)
        if features['request_rate'] < 50:
            legitimacy_score += 0.1
        
        is_legitimate = legitimacy_score > self.false_positive_threshold
        
        return {
            'legitimacy_score': legitimacy_score,
            'is_likely_legitimate': is_legitimate,
            'recommendation': 'whitelist' if is_legitimate else 'continue_monitoring',
            'features': features
        }
    
    def train_on_feedback(self, features, is_legitimate):
        """
        Train the model based on feedback.
        
        Args:
            features (dict): Feature vector
            is_legitimate (bool): Whether the traffic was legitimate
        """
        self.training_data.append({
            'features': features,
            'label': is_legitimate
        })
        logger.info(f"Added training sample. Total samples: {len(self.training_data)}")
    
    def get_model_stats(self):
        """Get statistics about the ML model."""
        return {
            'training_samples': len(self.training_data),
            'false_positive_threshold': self.false_positive_threshold
        }
