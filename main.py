from src.simulation import load_simulation_data
from src.alerts import generate_alerts
from src.report_generator import save_report
from src.visualization import create_chart

print("====== WEATHER FORECAST & ALERT APPLICATION ======")

# Load simulation weather data
data = load_simulation_data()

city = data["city"]
temp = data["temperature"]
humidity = data["humidity"]
condition = data["condition"]

print("\n====== WEATHER REPORT ======")

print(f"City: {city}")
print(f"Temperature: {temp}°C")
print(f"Humidity: {humidity}%")
print(f"Condition: {condition}")

# Generate alerts
alerts = generate_alerts(temp, humidity, condition)

print("\n====== ALERTS ======")

if alerts:
    for alert in alerts:
        print(f"⚠ {alert}")
else:
    print("No alerts")

# Save report
save_report(city, temp, humidity, condition)

# Create chart
create_chart(city, temp, humidity)

print("\nCSV Report Generated!")
print("Chart Generated!")