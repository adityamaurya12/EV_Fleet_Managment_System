import requests
import time
import random
import threading

API_URL = "http://localhost:8000/api/v1/telemetry"

class VehicleSimulator:
    def __init__(self, vehicle_id, scenario="normal"):
        self.vehicle_id = vehicle_id
        self.scenario = scenario

        self.speed = 0
        self.motor_rpm = 0
        self.battery_voltage = 62.0
        self.soc = 100 if scenario == "normal" else 8
        self.motor_temp = 110
        self.battery_temp = 25

    def update_state(self):
        if self.scenario == "normal":
            if self.speed < 60:
                self.speed += random.uniform(0.5, 2.0)
            self.motor_rpm = self.speed * 90
            self.motor_temp += 0.2
            if self.soc > 50:
                self.soc -= 0.01

        elif self.scenario == "low_battery":
            self.speed = random.uniform(20, 30)
            self.motor_rpm = self.speed * 90
            self.soc = max(5, self.soc - 0.05)
            self.motor_temp = 35
            self.battery_temp = 30

        elif self.scenario == "overheating":
            self.speed = random.uniform(40, 60)
            self.motor_rpm = self.speed * 90
            self.motor_temp = min(105, self.motor_temp + 0.5)
            self.battery_temp = min(65, self.battery_temp + 0.3)
            self.soc = max(30, self.soc - 0.02)

        self.battery_voltage = 48 + (self.soc / 100) * 16

    def generate_payload(self):
        self.update_state()
        return {
            "vehicle_id": self.vehicle_id,
            "timestamp": int(time.time() * 1000),
            "data": {
                "speed": round(self.speed, 1),
                "motor_rpm": int(self.motor_rpm),
                "battery_voltage": round(self.battery_voltage, 1),
                "battery_current": round(-self.speed * 1.8, 1),
                "soc": round(self.soc, 1),
                "motor_temp": round(self.motor_temp, 1),
                "battery_temp": round(self.battery_temp, 1),
            },
        }

    def run(self):
        print(f"Starting simulator: {self.vehicle_id} ({self.scenario})")
        while True:
            try:
                payload = self.generate_payload()
                r = requests.post(API_URL, json=payload)
                if r.status_code == 200:
                    print(
                        f"{self.vehicle_id} | Speed={payload['data']['speed']} km/h | "
                        f"SOC={payload['data']['soc']}% | Temp={payload['data']['motor_temp']}°C"
                    )
                else:
                    print(f"{self.vehicle_id} | Error: {r.status_code}")
                time.sleep(5)
            except Exception as e:
                print("Error:", e)
                time.sleep(120)


if __name__ == "__main__":
    vehicles = [
        VehicleSimulator("EV001", "normal"),
        VehicleSimulator("EV002", "low_battery"),
        VehicleSimulator("EV003", "overheating"),
    ]

    threads = [threading.Thread(target=v.run) for v in vehicles]
    for t in threads:
        t.start()

    for t in threads:
        t.join()
