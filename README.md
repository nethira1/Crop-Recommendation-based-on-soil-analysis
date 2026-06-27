# 🌾 Crop Recommendation System

A full-featured Flask web application for crop recommendation based on soil analysis.

---

## 📁 Project Structure

```
crop_recommendation/
├── app.py                  ← Main Flask application
├── requirements.txt        ← Python dependencies
├── model.pkl               ← Your trained ML model (place here)
├── crop_app.db             ← SQLite database (auto-created)
│
├── modules/
│   ├── weather.py          ← Module 1: Weather Advisory
│   ├── soil_health.py      ← Module 2: Soil Health Dashboard
│   ├── profit_calculator.py← Module 3: Profit Calculator
│   ├── fertilizer.py       ← Module 4: Fertilizer Recommendation
│   └── pest_data.py        ← Module 5: Pest & Disease Alert
│
└── templates/
    ├── base.html           ← Common layout with sidebar
    ├── home.html
    ├── register.html
    ├── login.html
    ├── input.html
    ├── predict.html
    ├── weather.html        ← Module 1
    ├── soil_dashboard.html ← Module 2
    ├── profit.html         ← Module 3
    ├── fertilizer.html     ← Module 4
    ├── pest_alert.html     ← Module 5
    ├── compare.html        ← Module 6
    └── history.html        ← Module 7
```

---

## ⚡ Quick Setup

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Place your ML model
Copy your trained model file as `model.pkl` in the project root folder.

Your model must be trained with `sklearn` and support `predict_proba()`.
Example training code:
```python
from sklearn.ensemble import RandomForestClassifier
import pickle

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pickle.dump(model, open('model.pkl', 'wb'))
```

### Step 3 — (Optional) Add Weather API Key
Open `modules/weather.py` and replace:
```python
API_KEY = "YOUR_API_KEY_HERE"
```
Get your free API key at: https://openweathermap.org/api
Without it, the app runs in demo mode with sample weather data.

### Step 4 — Run the application
```bash
python app.py
```

Open your browser: **http://127.0.0.1:5000**

---

## 🌟 Modules Included

| # | Module | Route |
|---|--------|-------|
| 1 | Weather-Based Advisory | /weather |
| 2 | Soil Health Dashboard | /soil-dashboard |
| 3 | Crop Profit Calculator | /profit |
| 4 | Fertilizer Recommendation | /fertilizer |
| 5 | Pest & Disease Alert | /pest-alert |
| 6 | Crop Comparison Tool | /compare |
| 7 | Prediction History + PDF | /history |

---

## 📊 Model Input Features (in order)

The model must accept exactly 7 features:
1. N (Nitrogen)
2. P (Phosphorus)
3. K (Potassium)
4. Temperature
5. Humidity
6. pH
7. Rainfall

---

## 🔧 Demo Mode (No model.pkl)

If `model.pkl` is not found, the app runs in demo mode:
- Prediction will show "Rice" as the predicted crop
- All other modules work normally with the input values

---

## 📦 Requirements

- Python 3.8+
- Flask
- scikit-learn
- numpy
- fpdf2
- requests
