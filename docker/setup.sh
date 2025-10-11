#!/bin/bash
# Aurora Shield Docker Demo Setup Script
# INFOTHON 5.0 - Complete Local Environment

echo "🛡️  Aurora Shield - INFOTHON 5.0 Docker Demo Setup"
echo "=================================================="

# Change to the root directory where docker-compose.yml is located
cd "$(dirname "$0")/.."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   Download from: https://www.docker.com/get-started"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker and Docker Compose are installed"

# Create logs directory
mkdir -p logs

# Ensure the external network exists for docker-compose
echo "Checking for required external network 'as_aurora-net'..."
if ! docker network inspect as_aurora-net > /dev/null 2>&1; then
    echo "Creating external network 'as_aurora-net'..."
    docker network create --driver bridge as_aurora-net || {
        echo "❌ Failed to create 'as_aurora-net'. Please check Docker network settings."
        exit 1
    }
    echo "✅ External network 'as_aurora-net' created successfully"
else
    echo "✅ External network 'as_aurora-net' already exists"
fi

# Stop any existing containers
echo "🧹 Stopping any existing containers..."
docker-compose stop
docker-compose rm -f

echo "✅ Containers stopped and removed. Recreating environment now..."

# Build the Aurora Shield image
echo "🔨 Building Aurora Shield Docker image (pulling newer base images when available)..."
docker-compose build --pull

# Start the complete environment
echo "🚀 Starting Aurora Shield Demo Environment..."
docker-compose up -d --remove-orphans

# Wait for services to be ready with skip option
echo "⏳ Waiting 30 seconds for services to start..."
echo "Press Ctrl+C to skip waiting..."
sleep 30 &
wait $!

# Simple verification
echo
echo "🔎 Verifying services..."
echo "-- Running containers:"
docker-compose ps

echo
echo "✅ Setup complete! All services have been started."
echo
echo "🎉 Aurora Shield Demo Environment is ready!"
echo
echo "📊 Main Access Points:"
echo "   🛡️  Aurora Shield Dashboard: http://localhost:8080"
echo "   🌐  Service Management Dashboard: python service_dashboard.py (then http://localhost:5000)"
echo "   🔐  Login: admin/admin123 or user/user123"
echo
echo "   🏠  Protected Web App: http://localhost:80"
echo "   ⚖️  Load Balancer: http://localhost:8090"
echo
echo "📈 Monitoring Stack:"
echo "   📊  Kibana (Logs): http://localhost:5601"
echo "   📈  Grafana (Metrics): http://localhost:3000 (admin/admin)"
echo "   🎯  Prometheus: http://localhost:9090"
echo
echo "⚔️  Attack Simulation:"
echo "   🌐  Attack Simulator Web Interface: http://localhost:5001"
echo "   💥  Configure attacks, set request rates, target selection"
echo "   📊  Real-time attack statistics and monitoring"
echo
echo "🛑 Management Commands:"
echo "   Stop everything: docker-compose down"
echo "   View logs: docker-compose logs -f [service-name]"
echo "   Service dashboard: python service_dashboard.py"