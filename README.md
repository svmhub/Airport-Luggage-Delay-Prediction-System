# 🛄 Airport Luggage Delay Prediction System

## Overview

The **Airport Luggage Delay Prediction System** is an end-to-end Machine Learning application developed to predict baggage handling delays in modern airport conveyor systems.

The project integrates data preprocessing, feature engineering, machine learning, model evaluation, and deployment through an interactive Streamlit dashboard.

---

## Project Objectives

- Predict airport luggage handling

## Recommender Foder Structure
```
Airport-Luggage-Delay-Prediction-System/
│
├── Luggage_Handling_App.py
├── requirements.txt
├── README.md
├── LICENSE
├── data/
│   ├── luggage_dataset.csv
│   ├── EDA_Correlation_Report.csv
│   ├── eda_processed_dataset.csv
│   ├── model_evaluation.csv
│   ├── model_comparison.csv
│   ├── feature_importance.csv
│   ├── cleaned_luggage_dataset.csv
│   ├── feature_engineered_dataset.csv
│   ├── preprocessor.pkl
│
├── models/
|   ├── pipeline.pkl(Not uploaded yet)
│
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_Feature_Engineering.ipynb
│   ├── 05_Model_Building.ipynb
│   └── 06_Model_Evaluation.ipynb
│
├── pages/
│   ├── home.py
│   ├── feature.py
│   ├── about.py
│   ├── dataset.py
│   ├── dashboard.py
│   ├── prediction.py
│   └── performance.py
│
├── utils/
│   ├── helper.py
│   ├── constants.py(I did not use it anywhere)
│
└── srv/
│   ├── actual_vs_predict.png
```
