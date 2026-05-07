# Simulation-Based Weather Forecast & Alert Application

A modular Python-based Weather Forecast and Alert System that uses simulated weather data to analyze environmental conditions, generate automated alerts, create CSV reports, and visualize weather statistics using charts.

This project demonstrates practical Python development concepts including JSON handling, modular programming, automation logic, file management, data visualization, and report generation.

---

## Project Overview

The application simulates weather forecasting using JSON-based weather datasets instead of relying on external weather APIs. It processes weather conditions such as temperature, humidity, and rain status, then generates alerts and reports automatically.

The project is designed for:
- Beginner Python developers
- Academic mini-projects
- Portfolio demonstrations
- Simulation-based forecasting systems

---

## Features

- Simulation-Based Weather Forecasting
- High Temperature Alerts
- High Humidity Alerts
- Rain Alerts
- CSV Report Generation
- Weather Visualization Charts
- JSON-Based Data Handling
- Modular Python Architecture
- Offline Execution (No API Dependency)

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| JSON | Weather simulation data |
| Pandas | CSV report generation |
| Matplotlib | Data visualization |
| VS Code | Development environment |
| Git & GitHub | Version control |

---

## Project Structure

```text
Weather-Forecast-Alert-Application/
│
├── data/
│   └── sample_weather.json
│
├── docs/
│
├── images/
│   ├── weather_chart.png
│   ├── project_structure.png
│   └── terminal_output.png
│
├── outputs/
│   └── weather_report.csv
│
├── reports/
│
├── src/
│   ├── alerts.py
│   ├── report_generator.py
│   ├── simulation.py
│   └── visualization.py
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## How the Project Works

### Step 1 — Weather Simulation

Weather data is stored inside:

```text
data/sample_weather.json
```

Example:

```json
{
    "city": "Delhi",
    "temperature": 29,
    "humidity": 85,
    "condition": "heavy rain"
}
```

---

### Step 2 — Data Processing

The system:
- reads JSON weather data
- analyzes temperature and humidity
- checks weather conditions
- generates alerts automatically

---

### Step 3 — Alert Generation

The application generates alerts such as:
- High Temperature Alert
- High Humidity Alert
- Rain Alert

---

### Step 4 — Report Generation

The processed weather data is saved into:

```text
outputs/weather_report.csv
```

---

### Step 5 — Data Visualization

Weather statistics are visualized using Matplotlib and saved as:

```text
images/weather_chart.png
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Vayu-143/simulation-weather-forecast-alert-application.git
```

Move into project directory:

```bash
cd simulation-weather-forecast-alert-application
```

Install required libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python main.py
```

---

## Sample Output

```text
====== WEATHER REPORT ======

City: Delhi
Temperature: 29°C
Humidity: 85%
Condition: heavy rain

====== ALERTS ======

⚠ High Humidity Alert
⚠ Rain Alert

CSV Report Generated!
Chart Generated!
```

---

## Generated Outputs

### CSV Report

Location:

```text
outputs/weather_report.csv
```

---

### Weather Chart

Location:

```text
images/weather_chart.png
```

---

## Screenshots

### Project Structure

![Project Structure](images/project_structure.png)

---

### Terminal Output

![Terminal Output](images/Terminal_output.png)

---

### Weather Chart

![Weather Chart](images/weather_chart.png)

---

## Learning Outcomes

This project helped in understanding:

- Python Programming
- JSON File Handling
- Modular Architecture
- Automation Logic
- Data Visualization
- CSV File Generation
- GitHub Workflow
- Project Structuring
- Alert Systems

---

## Future Improvements

Possible future enhancements:

- GUI Dashboard
- Streamlit Web Application
- SQLite Database Integration
- Multi-City Simulation
- Historical Weather Analysis
- Machine Learning Forecasting
- Email Alert System

---

## Author

### Vayunandan Mishra

GitHub:
https://github.com/Vayu-143

---

## Repository Link

https://github.com/Vayu-143/simulation-weather-forecast-alert-application

---

## License

This project is developed for educational and portfolio purposes.