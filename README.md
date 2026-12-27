# 🍔 Food Delivery Time Predictor

## 📌 Project Overview

The Food Delivery Time Predictor is a Machine Learning project that predicts how long a food delivery order will take based on different factors such as distance, weather, traffic, vehicle type, and order details.

The main goal is to estimate food delivery time using historical delivery data.

## 🎯 Project Objectives

- Predict the estimated food delivery time.
- Understand how different factors affect delivery duration.
- Apply Machine Learning techniques to a real-world problem.
- Build an interactive web application for predictions.

## 📊 Dataset

The project uses a dataset containing 5,000 food delivery records and 15 columns.

Important features include:
- Distance
- Weather
- Traffic
- Vehicle Type
- Number of Items
- Courier Experience
- Estimated Preparation Time

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Regressor
- Joblib
- Streamlit

## 🤖 Machine Learning Model

A Random Forest Regression model was trained using a preprocessing and machine learning pipeline.

### Model Performance

| Metric | Result |
|---|---:|
| MAE | 5.442 |
| RMSE | 7.189 |
| R² Score | 0.722 |

## 🌐 Web Application

An interactive application was developed using Streamlit.

Users can enter delivery details and receive a predicted delivery time.

## 📁 Project Structure

```text
food-delivery-time-predictor/
│
├── data set/
├── images/
├── models/
├── notebooks/
├── README.md
├── requirements.txt
└── app.py
```

## 🚀 How to Run the Project

1. Clone this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:

```bash
python -m streamlit run app.py
```

## 👩‍💻 Author

Developed as a Machine Learning portfolio project.
