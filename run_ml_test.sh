#!/bin/bash
# Quick test script for the ML Anomaly Detector
# Run: ./run_ml_test.sh

set -e

echo "=========================================="
echo "Aurora Shield ML Anomaly Detector Test"
echo "=========================================="

# --- Local (Recommended for quick test) ---
if [ "$1" == "local" ]; then
    echo "Running locally..."
    python test_ml_detector.py
    exit 0
fi

# --- Docker Compose (Full stack) ---
if [ "$1" == "docker" ]; then
    echo "Running with Docker Compose..."

    # Create the network if it doesn't exist
    if ! docker network ls | grep -q "as_aurora-net"; then
        echo "Creating Docker network as_aurora-net..."
        docker network create as_aurora-net
    fi

    # Build and run the test
    docker compose build aurora-shield
    docker compose up --build ml-test --no-deps

    echo ""
    echo "Test complete!"
    exit 0
fi

# --- Full Stack with Services ---
if [ "$1" == "full" ]; then
    echo "Starting full Aurora Shield stack..."

    # Create the network if it doesn't exist
    if ! docker network ls | grep -q "as_aurora-net"; then
        echo "Creating Docker network as_aurora-net..."
        docker network create as_aurora-net
    fi

    # Start the full stack
    docker compose up --build

    echo ""
    echo "Stack is running. Access the dashboard at http://localhost:8080"
    echo "Logs from the ML test will appear above."
    exit 0
fi

# Default: show usage
echo "Usage: $0 [local|docker|full]"
echo ""
echo "  local  - Run the test directly with Python (fastest)"
echo "  docker - Build and run just the ML test container"
echo "  full   - Start the entire Aurora Shield stack with all services"
echo ""
echo "Examples:"
echo "  $0 local           # Quick test locally (~5s)"
echo "  $0 docker          # Run in Docker container only"
echo "  $0 full            # Full stack with all services (elasticsearch, redis, etc.)"
