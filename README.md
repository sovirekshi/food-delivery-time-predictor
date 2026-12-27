# 🍔 Food Delivery Time Predictor

A Machine Learning project that predicts the estimated delivery time of food orders based on order details, distance, traffic, weather conditions and courier experience.

## 📌 Project Overview

Food delivery platforms need accurate delivery time estimates to improve customer experience and delivery operations.

This project uses Machine Learning to predict how many minutes a food order will take to reach the customer.

The model is integrated into an interactive web application built using Streamlit.

## 🎯 Project Objectives

- Predict food delivery time in minutes.
- Understand the factors affecting delivery time.
- Perform data cleaning and exploratory data analysis.
- Train and evaluate a Machine Learning regression model.
- Build an interactive web application for real-time predictions.

## 📊 Dataset

The project uses a food delivery dataset containing 5,000 records and 15 columns.

Important input features include:

- Distance (km)
- Weather conditions
- Traffic conditions
- Vehicle type
- Number of items
- Courier experience
- Estimated preparation time
- Order hour
- Order day

**Target Variable:** `actual_delivery_min`

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Regressor

The model was trained using a Scikit-learn Pipeline.

Model parameters:
- Number of estimators: 200
- Maximum depth: 10
- Random state: 42

### Model Performance

| Evaluation Metric | Score |
|---|---:|
| MAE | 5.442 minutes |
| RMSE | 7.189 minutes |
| R² Score | 0.722 |
| 5-Fold CV MAE | 5.490 minutes |

These results are based on the model evaluation performed during development.

## 🌐 Web Application

The project includes an interactive Streamlit application where users can enter delivery details and receive an estimated delivery time.

## 📂 Project Structure

```text
food-delivery-time-predictor/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── food_delivery_data.csv
│
├── images/
│
├── models/
│   └── food_delivery_time_predictor.pkl
│
└── notebooks/
    └── Food_Delivery_Time_Predictor.ipynb
```

## ⚙️ How to Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/sovirekshi/food-delivery-time-predictor.git
```

### 2. Open the project folder

```bash
cd food-delivery-time-predictor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📈 Key Learnings

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Feature selection
- Machine Learning model training
- Regression evaluation metrics
- Scikit-learn Pipelines
- Model saving and loading using Joblib
- Building web applications using Streamlit

## 🔮 Future Improvements

- Add a late-delivery classification model.
- Improve prediction accuracy through further model tuning.
- Integrate real-time traffic and weather information.
- Improve the user interface.
- Deploy the application online.

## 👩‍💻 Project Type

Machine Learning | Regression | Python | Streamlit

---

**Note:** This project currently predicts delivery time in minutes. Late-delivery classification is a planned future improvement, not an implemented feature.
