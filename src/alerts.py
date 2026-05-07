def generate_alerts(temp, humidity, condition):

    alerts = []

    if temp > 35:
        alerts.append("High Temperature Alert")

    if humidity > 80:
        alerts.append("High Humidity Alert")

    if "rain" in condition.lower():
        alerts.append("Rain Alert")

    return alerts