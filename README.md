# 📚 Library Energy Usage During Exams

This project aims to forecast library energy consumption during exam periods by
combining historical energy usage data with exam calendar information.
The system predicts short-term energy demand using time-series forecasting and
visualizes the results through an interactive dashboard.

The project demonstrates how event-based factors such as exams can significantly
impact energy usage patterns in public facilities like libraries.

---

## 🎯 Project Objectives

- Analyze historical library energy usage
- Incorporate exam schedules to reflect increased library occupancy
- Forecast short-term energy consumption during exam periods
- Visualize predicted energy demand using a simple and interactive dashboard

---

## 🗂 Project Structure

Library-Energy-During-Exams/
├── app.py
├── energy_usage.csv
├── exam_calendar.csv
├── requirements.txt
├── README.md
└── TECHNOLOGIES.md


---

## 📊 Dataset Description

### energy_usage.csv
Contains historical daily energy consumption data of the library.

- `energy_kWh`: Daily energy usage in kilowatt-hours

### exam_calendar.csv
Represents exam-related impact on energy usage.

- `exam_weight`: Weight factor indicating higher energy usage during exams

> Synthetic data is used due to data privacy and availability constraints.

---

## 🔮 Methodology

- Historical energy usage data is merged with exam calendar data
- Exam periods are weighted to simulate increased energy demand
- Holt-Winters Exponential Smoothing is applied for time-series forecasting
- The predicted energy usage is displayed using a gauge visualization

---

## 📈 Visualization

- Web-based dashboard built using Streamlit
- Gauge chart representing predicted energy usage percentage
- Color indicators:
  - Green – Normal usage
  - Orange – High usage
  - Red – Peak energy demand

---

## 🚀 How to Run the Project

1. Install required dependencies:
```bash
pip install -r requirements.txt

2. Run the application:

python -m streamlit run app.py


3. Open the browser and navigate to:

http://localhost:8501