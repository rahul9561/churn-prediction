# Churn Prediction

[![Status](https://img.shields.io/badge/status-production-green)]()
[![Language](https://img.shields.io/badge/python-3.13-blue)]()

Predict customer churn using a **full-stack ML pipeline** deployed with Django REST Framework.

---

## Project Overview
This project demonstrates a full-stack approach to building and deploying an ML model:

- Data preprocessing, training, and serialization of model + scaler.
- Serving predictions via **Django REST Framework**.
- Simple examples to call the API for single prediction requests.

The model used in the canonical example is a tree-based classifier (RandomForest), but you can swap it with Logistic Regression, XGBoost, LightGBM, etc.

---

## Features
- Model training & evaluation scripts.
- Persistent model artifacts: `ml/models/churn_model.pkl` and `ml/models/scaler.pkl`.
- REST API for predictions.
- Example client calls (cURL & Python).
- Easy to extend for batch predictions or model swapping.
- Dashboard screenshot to visualize predictions.

![Churn Dashboard](screenshots/churn_dashboard.png)

---

## Tech Stack
- Python 3.13  
- Django  
- Django REST Framework  
- scikit-learn  
- pandas, numpy  
- joblib  
- Docker  

---

## Repo Structure




---

## Getting Started

### Prerequisites
- Python 3.13  
- pip  
- virtualenv (recommended)  
- Git  

### Install
```bash
git clone https://github.com/rahul9561/churn-prediction.git
cd churn-prediction
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
