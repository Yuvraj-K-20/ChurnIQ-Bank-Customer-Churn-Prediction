# 🏦 Bank Customer Churn Prediction System Using Machine Learning

> **A Full-Stack AI/ML Solution for Predicting Retail Bank Customer Attrition & Real-Time Risk Tiering**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.2+-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-18.2+-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-4.3+-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-3.3+-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)

---

## 📌 Project Overview

Customer attrition (commonly known as **Customer Churn**) is a primary driver of revenue loss in retail banking. Research indicates that acquiring a new banking customer costs **5 to 7 times more** than retaining an existing client. 

This project provides an end-to-end data science and software engineering solution:
1. **Exploratory Data Analysis (EDA):** Deep analysis of 10,000 retail bank customer records across demographic, financial, and behavioral features.
2. **Predictive Machine Learning:** Comparative evaluation of 5 supervised classification algorithms, identifying **Gradient Boosting Classifier (87.20% Accuracy)** as the champion model.
3. **REST API Backend:** High-performance **FastAPI** microservice serving model inference endpoints with Pydantic payload validation.
4. **Interactive Dashboard Frontend:** A modern **React.js / Vite / Tailwind CSS** web portal enabling branch managers to evaluate customer churn risk in real-time.

---

## 🎓 Student Credentials & Academic Metadata

- **Project Title:** Bank Customer Churn Prediction System Using Machine Learning
- **Degree:** Bachelor of Computer Applications (BCA)
- **Student Name:** YUVRAJ
- **Enrollment Number:** 240207
- **Project Guide:** Mrs. Priyanka Pal (Assistant Professor)
- **Head of Department:** Mrs. Ritu Malik Siwatch
- **Department:** Department of Computer Applications
- **University:** Starex University, Gurugram, Haryana
- **Academic Session:** 2025 – 2026

---

## 📊 Dataset & Exploratory Data Analysis

The predictive pipeline is trained on the **Bank Customer Churn Records** dataset consisting of **10,000 customer records** across **18 attributes**.

### Key Dataset Statistics
- **Total Customer Records:** 10,000
- **Retained Customers (`Exited = 0`):** 7,962 (79.62%)
- **Churned Customers (`Exited = 1`):** 2,038 (20.38%)
- **Missing / Duplicate Records:** 0 (Clean baseline)

### Key Exploratory Insights
| Feature Attribute | Key Observation / Strategic Insight |
| :--- | :--- |
| **Age** | Mean age of retained clients is **37.4 yrs**, whereas churned clients average **44.8 yrs**. Clients in the 45–65 age group display a high churn rate (>50%). |
| **Geography** | Customers residing in **Germany** exhibit a **32.48% churn rate**, double the rates in France (16.15%) and Spain (16.67%). |
| **NumOfProducts** | Clients with **2 products** have the lowest churn rate (**7.58%** - Optimal retention). Clients holding 3 or 4 products display >80% churn risk. |
| **IsActiveMember** | Inactive accounts exhibit a **26.8% churn rate**, compared to **14.3%** for active members. |
| **Complain** | Logged customer complaints correlate with **99% churn propensity**, making it a top predictor. |

---

## 🤖 Machine Learning Pipeline & Model Benchmarking

A rigorous machine learning pipeline was constructed:
1. **Preprocessing:** Dropped identifiers (`RowNumber`, `CustomerId`, `Surname`).
2. **Encoding:** One-Hot Encoding applied to `Geography`, `Gender`, and `Card Type`.
3. **Scaling:** `StandardScaler` applied for linear & distance-based models.
4. **Dataset Partitioning:** 80:20 Stratified Train-Test Split (8,000 Train / 2,000 Test).

### Classifier Benchmark Results (2,000 Held-Out Test Records)

| Model Name | Classification Accuracy (%) | Precision (Class 1) | Recall (Class 1) | F1-Score (Class 1) | Champion Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 🥇 **Gradient Boosting Classifier** | **87.20%** | **0.79** | **0.51** | **0.62** | 🏆 **Champion Model** |
| 🥈 **Random Forest Classifier** | 86.85% | 0.80 | 0.48 | 0.60 | Competitive Baseline |
| 🥉 **K-Nearest Neighbors (KNN)** | 81.50% | 0.60 | 0.28 | 0.38 | Distance Baseline |
| 4️⃣ **Logistic Regression** | 81.30% | 0.62 | 0.21 | 0.32 | Linear Baseline |
| 5️⃣ **Decision Tree Classifier** | 78.95% | 0.49 | 0.54 | 0.51 | Tree Baseline |

### Feature Importance Weights (Gradient Boosting)
1. **Customer Age:** 31.4%
2. **Complaint History:** 26.2%
3. **Number of Products:** 16.8%
4. **Active Membership Status:** 11.5%
5. **Account Balance:** 6.3%

---

## 🏗️ Full-Stack System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              FRONTEND LAYER                                 │
│  React.js + Vite + Tailwind CSS Single Page Application (SPA)              │
│  - Parameter Input Forms (Credit Score, Age, Balance, Geography, etc.)      │
│  - Real-Time Churn Probability Speedometer Gauge                            │
│  - Dynamic Risk Tier Badges (Low, Medium, High Risk Tiers)                 │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                HTTP POST /predict (JSON Payload)
                                       │
┌──────────────────────────────────────▼──────────────────────────────────────┐
│                              BACKEND REST API                               │
│  FastAPI (Uvicorn ASGI Server)                                              │
│  - Pydantic Schema Validation                                               │
│  - CORS Middleware Handler                                                  │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                Data Matrix Vector
                                       │
┌──────────────────────────────────────▼──────────────────────────────────────┐
│                             PREDICTION ENGINE                               │
│  - Transformer Pipeline (joblib: preprocessor.pkl)                          │
│  - Champion Classifier (joblib: churn_model.pkl - Gradient Boosting)        │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                JSON Output Response
                                       │
┌──────────────────────────────────────▼──────────────────────────────────────┐
│  Output: {"prediction": 1, "probability": 0.7842}                          │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Installation & Setup Guide

### Prerequisites
- **Python:** 3.10 or higher
- **Node.js:** 18.0 or higher
- **Package Managers:** `pip` and `npm` / `bun`

---

### 1. Clone the Repository & Navigate to Workspace
```bash
git clone https://github.com/yuvraj-240207/Bank_Customer_Churn_AI_Project.git
cd Bank_Customer_Churn_AI_Project
```

---

### 2. Backend Setup (FastAPI Microservice)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Start FastAPI server via Uvicorn
uvicorn app:app --reload --port 8000
```
- 🌐 **Backend Server:** `http://localhost:8000`
- 📖 **Interactive Swagger API Docs:** `http://localhost:8000/docs`

---

### 3. Frontend Setup (React.js + Vite)

Open a new terminal window:

```bash
# Navigate to Frontend directory
cd Frontend

# Install Node dependencies
npm install

# Start Vite development server
npm run dev
```
- 🖥️ **Web Application Portal:** `http://localhost:8081`

---

## 🔌 API Endpoint Documentation

### `POST /predict`
Submits customer demographic and financial attributes to compute churn risk.

#### Request Headers
`Content-Type: application/json`

#### Request Payload Body Example
```json
{
  "CreditScore": 650,
  "Geography": "Germany",
  "Gender": "Female",
  "Age": 42,
  "Tenure": 5,
  "Balance": 125000.0,
  "NumOfProducts": 1,
  "HasCrCard": 1,
  "IsActiveMember": 0,
  "EstimatedSalary": 75000.0,
  "Satisfaction_Score": 2,
  "Card_Type": "GOLD",
  "Point_Earned": 450
}
```

#### Response Example
```json
{
  "prediction": 1,
  "probability": 0.7842
}
```

---

## 🛡️ Managerial Risk Tiering Strategy

The system automatically stratifies predictions into actionable risk tiers for bank relationship managers:

| Risk Tier Badge | Churn Probability Range | Recommended Managerial Action |
| :--- | :---: | :--- |
| 🟢 **LOW RISK** | `< 30%` | Standard customer account; maintain general relationship. |
| 🟡 **MEDIUM RISK** | `30% - 59.9%` | Enroll client in digital engagement & loyalty reward programs. |
| 🔴 **HIGH RISK** | `>= 60%` | Immediate direct outreach by branch manager; offer personalized retention incentives (fee waivers, upgraded card tier). |

---

## 📂 Repository Directory Structure

```text
Bank_Customer_Churn_AI_Project/
├── Bank Customer Churn Prediction Using Machine Learning.ipynb # Complete EDA & Model Notebook
├── churn_model.pkl                          # Serialized Gradient Boosting Champion Model
├── preprocessor.pkl                         # Serialized StandardScaler Data Transformer
├── BANK_CUSTOMER_CHURN_PROJECT_REPORT.pdf    # Full Academic Project Report (PDF)
├── BANK_CUSTOMER_CHURN_PROJECT_REPORT.md    # Full Project Documentation (Markdown)
├── README.md                                # Project Documentation & Overview
├── backend/
│   ├── app.py                               # FastAPI REST Service & Endpoints
│   ├── churn_model.pkl
│   ├── preprocessor.pkl
│   └── venv/
└── Frontend/
    ├── package.json                         # Node Dependencies
    ├── vite.config.ts                       # Vite Configuration
    └── src/
        ├── App.tsx                          # Main React Dashboard Component
        ├── components/                      # UI Form & Gauge Components
        └── index.css                        # Tailwind CSS Styles
```

---

## 📜 License & Acknowledgements

This project was developed by **YUVRAJ** (Enrollment No.: **240207**) under the guidance of **Mrs. Priyanka Pal** for the award of the degree of **Bachelor of Computer Applications (BCA)** at **Starex University, Gurugram, Haryana**.

Special thanks to the open-source communities behind `scikit-learn`, `FastAPI`, `React`, and `Tailwind CSS`.
