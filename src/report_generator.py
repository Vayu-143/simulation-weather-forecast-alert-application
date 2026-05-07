import pandas as pd

def save_report(city, temp, humidity, condition):

    report = pd.DataFrame({
        "City": [city],
        "Temperature": [temp],
        "Humidity": [humidity],
        "Condition": [condition]
    })

    report.to_csv("outputs/weather_report.csv", index=False)