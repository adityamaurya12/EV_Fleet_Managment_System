# 6 alert_rules.py
def high_temperature(data):
    motor_temp = data.get("motor_temp")
    battery_temp = data.get("battery_temp")

    if motor_temp is not None and motor_temp > 80:
        return "Motor temperature high", "WARNING"

    if battery_temp is not None and battery_temp > 50:
        return "Battery temperature high", "WARNING"


def critical_temperature(data):
    motor_temp = data.get("motor_temp")
    battery_temp = data.get("battery_temp")

    if motor_temp is not None and motor_temp > 100:
        return f"CRITICAL: Motor temperature {motor_temp}°C", "CRITICAL"

    if battery_temp is not None and battery_temp > 60:
        return f"CRITICAL: Battery temperature {battery_temp}°C", "CRITICAL"


def low_battery(data):
    soc = data.get("soc")
    if soc is not None and soc < 20:
        return f"Low battery: {soc}%", "WARNING"


def critical_battery(data):
    soc = data.get("soc")
    if soc is not None and soc < 10:
        return f"CRITICAL: Battery at {soc}%", "CRITICAL"


def abnormal_voltage(data):
    voltage = data.get("battery_voltage")
    if voltage is not None and (voltage < 48 or voltage > 84):
        return f"Abnormal voltage: {voltage}V", "WARNING"


def high_current_draw(data):
    current = data.get("battery_current")
    if current is not None and abs(current) > 150:
        return f"High current draw: {current}A", "WARNING"


ALERT_RULES = [
    ("critical_temperature", critical_temperature),
    ("high_temperature", high_temperature),
    ("critical_battery", critical_battery),
    ("low_battery", low_battery),
    ("abnormal_voltage", abnormal_voltage),
    ("high_current_draw", high_current_draw),
]
