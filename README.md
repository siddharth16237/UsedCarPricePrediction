# 🚗 Used Car Price Prediction

An end-to-end Machine Learning project that predicts the estimated selling price of a used car based on various features such as brand, model, year, fuel type, transmission, kilometers driven and other relevant attributes.

## 🎯 Project Overview

The main objective of this project is to build a Machine Learning model that accurately estimates the resale value of used cars.

The project involves data preprocessing, exploratory data analysis, feature engineering, model training, hyperparameter tuning and model evaluation.

## ✨ Features

- 📊 Exploratory Data Analysis (EDA)
- 🧹 Data Cleaning and Preprocessing
- 🔍 Feature Engineering and Feature Selection
- 🔠 Handling Categorical and Numerical Features
- 🤖 Multiple Machine Learning Regression Models
- ⚙️ Hyperparameter Tuning using RandomizedSearchCV
- 📈 Model Evaluation using R² Score and MAE
- 🌐 Flask-based Web Application for Price Prediction
- 📝 User-friendly HTML interface with input fields and dropdown options

## 🛠️ Technologies & Libraries Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Boosting Algorithms:** XGBoost, CatBoost
- **Web Framework:** Flask
- **Frontend:** HTML, CSS
- **Model Serialization:** Joblib

## 🤖 Machine Learning Models

The following regression algorithms were explored:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor
- CatBoost Regressor

Hyperparameter optimization was performed using **RandomizedSearchCV** with 5-fold cross-validation to identify the best-performing configurations.

## 📏 Model Evaluation

The models were evaluated using:

- **R² Score:** Measures how well the model explains the variance in car prices.
- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted prices.

## 🌐 Web Application

A Flask web application allows users to enter car details and get an estimated selling price.

### How it works:
1. Enter the required car details.
2. Select categorical features from dropdown menus.
3. Submit the information.
4. Get the predicted used car price.

## 🚀 Installation & Setup

**1. Clone the repository**

```bash
git clone <YOUR_REPOSITORY_URL>
cd Used-Car-Price-Prediction
```

**2. Install dependencies**

```bash
pip install pandas numpy scikit-learn matplotlib seaborn xgboost catboost flask joblib
```

**3. Run the Flask application**

```bash
python app.py
```

**4. Open in browser**

```text
http://127.0.0.1:5000/
```

## 📂 Project Structure

```text
Used-Car-Price-Prediction/
│
├── app.py
├── templates/
│   └── index.html
├── model.pkl
├── preprocessor.pkl
├── notebooks/
│   └── model_training.ipynb
├── dataset/
│   └── car_data.csv
└── README.md
```

## 📌 Future Improvements

- Improve prediction accuracy through advanced feature engineering.
- Experiment with additional Machine Learning algorithms.
- Optimize model performance through further hyperparameter tuning.
- Deploy the application on a cloud platform.

## 👨‍💻 Author

**Siddharth**

Aspiring Data Scientist | Machine Learning Enthusiast | Python Developer

---

⭐ If you find this project interesting, feel free to star the repository!
