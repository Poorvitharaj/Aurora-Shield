"""
Web dashboard for Aurora Shield monitoring and control.
"""

from flask import Flask, render_template_string, jsonify, request
import time
import logging

logger = logging.getLogger(__name__)


class WebDashboard:
    """Web-based dashboard for monitoring and control."""
    
    def __init__(self, shield_manager):
        """
        Initialize web dashboard.
        
        Args:
            shield_manager: Main Aurora Shield manager instance
        """
        self.app = Flask(__name__)
        self.shield_manager = shield_manager
        self._setup_routes()
    
    def _setup_routes(self):
        """Setup dashboard routes."""
        
        @self.app.route('/')
        def dashboard():
            """Main dashboard page."""
            template = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Aurora Shield Dashboard</title>
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <style>
                    * {
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                    }
                    body {
                        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        min-height: 100vh;
                        padding: 20px;
                    }
                    .container {
                        max-width: 1400px;
                        margin: 0 auto;
                    }
                    .header {
                        background: white;
                        padding: 30px;
                        border-radius: 10px;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                        margin-bottom: 20px;
                    }
                    h1 {
                        color: #667eea;
                        font-size: 2.5em;
                        margin-bottom: 10px;
                    }
                    .subtitle {
                        color: #666;
                        font-size: 1.1em;
                    }
                    .status-bar {
                        background: white;
                        padding: 20px;
                        border-radius: 10px;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                        margin-bottom: 20px;
                        display: flex;
                        justify-content: space-around;
                        flex-wrap: wrap;
                    }
                    .status-item {
                        text-align: center;
                        padding: 10px 20px;
                    }
                    .status-value {
                        font-size: 2em;
                        font-weight: bold;
                        color: #667eea;
                    }
                    .status-label {
                        color: #666;
                        margin-top: 5px;
                    }
                    .grid {
                        display: grid;
                        grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                        gap: 20px;
                        margin-bottom: 20px;
                    }
                    .card {
                        background: white;
                        padding: 25px;
                        border-radius: 10px;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                    }
                    .card h2 {
                        color: #333;
                        margin-bottom: 15px;
                        font-size: 1.4em;
                        border-bottom: 2px solid #667eea;
                        padding-bottom: 10px;
                    }
                    .metric {
                        display: flex;
                        justify-content: space-between;
                        padding: 10px 0;
                        border-bottom: 1px solid #eee;
                    }
                    .metric:last-child {
                        border-bottom: none;
                    }
                    .metric-label {
                        color: #666;
                    }
                    .metric-value {
                        font-weight: bold;
                        color: #333;
                    }
                    .alert {
                        background: #fff3cd;
                        border-left: 4px solid #ffc107;
                        padding: 15px;
                        margin-top: 15px;
                        border-radius: 5px;
                    }
                    .alert.danger {
                        background: #f8d7da;
                        border-left-color: #dc3545;
                    }
                    .alert.success {
                        background: #d4edda;
                        border-left-color: #28a745;
                    }
                    .btn {
                        background: #667eea;
                        color: white;
                        border: none;
                        padding: 10px 20px;
                        border-radius: 5px;
                        cursor: pointer;
                        font-size: 1em;
                        margin: 5px;
                    }
                    .btn:hover {
                        background: #5568d3;
                    }
                    .btn.danger {
                        background: #dc3545;
                    }
                    .btn.danger:hover {
                        background: #c82333;
                    }
                    .log-entry {
                        padding: 8px;
                        margin: 5px 0;
                        background: #f8f9fa;
                        border-radius: 5px;
                        font-size: 0.9em;
                    }
                    .refresh-indicator {
                        display: inline-block;
                        width: 10px;
                        height: 10px;
                        background: #28a745;
                        border-radius: 50%;
                        animation: pulse 2s infinite;
                    }
                    @keyframes pulse {
                        0%, 100% { opacity: 1; }
                        50% { opacity: 0.3; }
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>🛡️ Aurora Shield Dashboard</h1>
                        <p class="subtitle">Real-time DDoS Protection Monitoring & Control</p>
                        <span class="refresh-indicator"></span> Live Updates
                    </div>
                    
                    <div class="status-bar" id="statusBar">
                        <div class="status-item">
                            <div class="status-value" id="protectionStatus">ACTIVE</div>
                            <div class="status-label">Protection Status</div>
                        </div>
                        <div class="status-item">
                            <div class="status-value" id="threatsBlocked">0</div>
                            <div class="status-label">Threats Blocked</div>
                        </div>
                        <div class="status-item">
                            <div class="status-value" id="activeMonitoring">0</div>
                            <div class="status-label">IPs Monitored</div>
                        </div>
                        <div class="status-item">
                            <div class="status-value" id="requestRate">0</div>
                            <div class="status-label">Requests/min</div>
                        </div>
                    </div>
                    
                    <div class="grid">
                        <div class="card">
                            <h2>🔍 Anomaly Detection</h2>
                            <div id="anomalyStats">
                                <div class="metric">
                                    <span class="metric-label">Monitored IPs</span>
                                    <span class="metric-value">0</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Blocked IPs</span>
                                    <span class="metric-value">0</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Total Anomalies</span>
                                    <span class="metric-value">0</span>
                                </div>
                            </div>
                        </div>
                        
                        <div class="card">
                            <h2>⚡ Rate Limiting</h2>
                            <div id="rateLimitStats">
                                <div class="metric">
                                    <span class="metric-label">Tracked Identifiers</span>
                                    <span class="metric-value">0</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Rate Limit</span>
                                    <span class="metric-value">10 req/s</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Burst Limit</span>
                                    <span class="metric-value">20</span>
                                </div>
                            </div>
                        </div>
                        
                        <div class="card">
                            <h2>🏅 IP Reputation</h2>
                            <div id="reputationStats">
                                <div class="metric">
                                    <span class="metric-label">Tracked IPs</span>
                                    <span class="metric-value">0</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Whitelisted</span>
                                    <span class="metric-value">0</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Blacklisted</span>
                                    <span class="metric-value">0</span>
                                </div>
                            </div>
                        </div>
                        
                        <div class="card">
                            <h2>🔄 Auto Recovery</h2>
                            <div id="recoveryStats">
                                <div class="metric">
                                    <span class="metric-label">Active Servers</span>
                                    <span class="metric-value">1</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Current Capacity</span>
                                    <span class="metric-value">1</span>
                                </div>
                                <div class="metric">
                                    <span class="metric-label">Recovery Actions</span>
                                    <span class="metric-value">0</span>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="card">
                        <h2>📊 Recent Activity</h2>
                        <div id="recentActivity">
                            <div class="log-entry">System initialized and monitoring started</div>
                        </div>
                    </div>
                    
                    <div class="card">
                        <h2>🎮 Control Panel</h2>
                        <button class="btn" onclick="refreshData()">🔄 Refresh Data</button>
                        <button class="btn" onclick="runSimulation()">🎯 Run Attack Simulation</button>
                        <button class="btn danger" onclick="resetSystem()">⚠️ Reset System</button>
                        <div id="controlMessages"></div>
                    </div>
                </div>
                
                <script>
                    function updateDashboard() {
                        fetch('/api/dashboard/stats')
                            .then(response => response.json())
                            .then(data => {
                                // Update status bar
                                document.getElementById('threatsBlocked').textContent = data.threats_blocked || 0;
                                document.getElementById('activeMonitoring').textContent = data.monitored_ips || 0;
                                
                                // Update anomaly detection
                                const anomalyDiv = document.getElementById('anomalyStats');
                                if (data.anomaly_detector) {
                                    anomalyDiv.innerHTML = `
                                        <div class="metric">
                                            <span class="metric-label">Monitored IPs</span>
                                            <span class="metric-value">${data.anomaly_detector.monitored_ips || 0}</span>
                                        </div>
                                        <div class="metric">
                                            <span class="metric-label">Blocked IPs</span>
                                            <span class="metric-value">${data.anomaly_detector.blocked_ips || 0}</span>
                                        </div>
                                        <div class="metric">
                                            <span class="metric-label">Total Anomalies</span>
                                            <span class="metric-value">${data.anomaly_detector.total_anomalies || 0}</span>
                                        </div>
                                    `;
                                }
                            })
                            .catch(error => console.error('Error updating dashboard:', error));
                    }
                    
                    function refreshData() {
                        updateDashboard();
                        showMessage('Data refreshed successfully', 'success');
                    }
                    
                    function runSimulation() {
                        showMessage('Attack simulation started...', 'warning');
                        fetch('/api/dashboard/simulate', { method: 'POST' })
                            .then(response => response.json())
                            .then(data => {
                                showMessage('Simulation completed: ' + data.message, 'success');
                                updateDashboard();
                            })
                            .catch(error => {
                                showMessage('Simulation error: ' + error, 'danger');
                            });
                    }
                    
                    function resetSystem() {
                        if (confirm('Are you sure you want to reset the system? This will clear all data.')) {
                            fetch('/api/dashboard/reset', { method: 'POST' })
                                .then(response => response.json())
                                .then(data => {
                                    showMessage('System reset successfully', 'success');
                                    updateDashboard();
                                })
                                .catch(error => {
                                    showMessage('Reset error: ' + error, 'danger');
                                });
                        }
                    }
                    
                    function showMessage(message, type) {
                        const div = document.getElementById('controlMessages');
                        div.innerHTML = `<div class="alert ${type}" style="margin-top: 15px;">${message}</div>`;
                        setTimeout(() => { div.innerHTML = ''; }, 5000);
                    }
                    
                    // Auto-refresh every 5 seconds
                    setInterval(updateDashboard, 5000);
                    
                    // Initial load
                    updateDashboard();
                </script>
            </body>
            </html>
            """
            return render_template_string(template)
        
        @self.app.route('/api/dashboard/stats')
        def get_stats():
            """Get all statistics for the dashboard."""
            return jsonify(self.shield_manager.get_all_stats())
        
        @self.app.route('/api/dashboard/simulate', methods=['POST'])
        def simulate_attack():
            """Trigger attack simulation."""
            result = self.shield_manager.run_simulation()
            return jsonify(result)
        
        @self.app.route('/api/dashboard/reset', methods=['POST'])
        def reset_system():
            """Reset the protection system."""
            self.shield_manager.reset_all()
            return jsonify({'status': 'success', 'message': 'System reset'})
    
    def run(self, host='0.0.0.0', port=8080, debug=False):
        """
        Run the dashboard.
        
        Args:
            host (str): Host to bind to
            port (int): Port to bind to
            debug (bool): Enable debug mode
        """
        logger.info(f"Starting Aurora Shield Dashboard on {host}:{port}")
        self.app.run(host=host, port=port, debug=debug)
