import matplotlib.pyplot as plt

def create_chart(city, temp, humidity):

    labels = ["Temperature", "Humidity"]
    values = [temp, humidity]

    plt.bar(labels, values)

    plt.title(f"Weather Data - {city}")

    plt.savefig("images/weather_chart.png")

    plt.close()