@app.get("/telemetry")
def get_telemetry():
    data = generate_sensor_data()
    alerts, risk_score = analyze_telemetry(data)

    return {
        "telemetry": data,
        "alerts": alerts,
        "risk_score": risk_score
    }
