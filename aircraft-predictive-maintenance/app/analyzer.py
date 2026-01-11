def analyze_telemetry(data):
    alerts = []
    risk_score = 0

    if data["engine_temp"] > 950:
        alerts.append("High engine temperature")
        risk_score += 3

    if data["vibration"] > 3.5:
        alerts.append("Excessive vibration")
        risk_score += 2

    if data["flight_cycles"] > 8:
        alerts.append("High flight cycle count")
        risk_score += 1

    return alerts, risk_score
