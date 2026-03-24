# 💳 Financial Fraud Detector

A fast and scalable fraud detection system designed for hackathon deployment. This application allows users to upload transaction datasets and instantly analyze fraud patterns using a machine learning-inspired approach.

---

## 🚀 Features

- Upload CSV dataset
- Detect fraudulent transactions
- KPI Dashboard:
  - Total Transactions
  - Fraud Detected
  - Fraud Rate
  - F1 Score
  - Recall
- Visualizations:
  - Pie Chart (Fraud vs Normal)
  - Line Chart (Fraud by Time)
- Fraud Pattern Count
- Insights Generation (time-based, category-based)

---

## 🏗️ Architecture

User → Streamlit UI → FastAPI Backend → Data Processing → Fraud Detection → Dashboard Output

---

## ⚡ Performance Optimization

- Handles large datasets efficiently
- Limits processing to 20,000 rows for speed
- Uses lightweight fraud scoring logic
- Response time < 5 seconds

---

## 🛠️ Tech Stack

- Frontend: Streamlit
- Backend: FastAPI
- Data Processing: Pandas, NumPy
- Visualization: Matplotlib

---

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt