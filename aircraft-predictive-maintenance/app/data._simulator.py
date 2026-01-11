import random
import time

def generate_sensor_data():
    """
    Simulates aircraft sensor telemetry
    """
    data = {
        "engine_temp": random.randint(800, 1050),     # Fahrenheit
        "vibration": round(random.uniform(0.1, 5.0), 2),
        "flight_cycles": random.randint(1, 10)
    }
    return data

if __name__ == "__main__":
    while True:
        telemetry = generate_sensor_data()
        print("Telemetry:", telemetry)
        time.sleep(2)
