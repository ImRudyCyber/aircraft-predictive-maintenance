# ✈️ Predictive Aircraft Maintenance Platform

## Overview
Airlines face high costs and operational disruptions due to unscheduled aircraft maintenance.
This project simulates aircraft sensor telemetry and analyzes maintenance risk using backend services.

## Features
- Simulated aircraft telemetry (engine temperature, vibration, flight cycles)
- Rule-based anomaly detection
- Maintenance risk scoring
- REST API for real-time telemetry access

## Architecture
- Python backend
- FastAPI REST service
- Modular analysis and simulation components

## API Endpoint
GET /telemetry

Example response:
```json
{
  "telemetry": {
    "engine_temp": 980,
    "vibration": 4.1,
    "flight_cycles": 9
  },
  "alerts": [
    "High engine temperature",
    "Excessive vibration"
  ],
  "risk_score": 5
}
