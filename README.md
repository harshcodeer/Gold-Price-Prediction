# Gold Price Prediction using Machine Learning

## Project Overview

The Gold Price Prediction project aims to develop a machine learning model that accurately predicts the price of gold (GLD) using historical financial market data. Gold prices are influenced by several economic and market factors, making price prediction a challenging regression problem. This project leverages historical market indicators and machine learning techniques to provide accurate and reliable price predictions.

## Problem Statement

Gold is one of the most valuable investment assets, and its price fluctuates due to changes in stock markets, currency exchange rates, oil prices, and other economic factors. Investors, financial analysts, and businesses often need accurate price predictions to make informed investment decisions. Traditional forecasting methods may not effectively capture complex relationships among these variables. Therefore, this project applies machine learning algorithms to model these relationships and improve prediction accuracy.

## Objective

The primary objectives of this project are:

* Predict future gold prices using historical financial data.
* Identify the relationship between market indicators and gold prices.
* Build a regression model capable of providing accurate predictions.
* Develop an interactive Streamlit application for real-time gold price prediction.
* Demonstrate an end-to-end machine learning workflow from data preprocessing to deployment.

## Dataset

The dataset contains historical records of gold prices and related financial indicators.

**Target Variable**

* GLD (Gold Price)

**Selected Features**

* SPX (S&P 500 Index)
* USO (United States Oil Fund)
* SLV (Silver Price ETF)
* EUR/USD Exchange Rate

These features were selected because they have significant economic relationships with gold prices:

* **SPX:** Represents stock market performance. During market uncertainty, investors often shift towards gold.
* **USO:** Oil prices influence inflation, which impacts gold prices.
* **SLV:** Silver prices generally move in correlation with gold prices.
* **EUR/USD:** Currency exchange rates affect the international price of gold.

## Data Preprocessing

The following preprocessing steps were performed:

* Loaded the dataset using Pandas.
* Checked for missing values.
* Removed unnecessary columns such as Date.
* Selected relevant input features.
* Split the dataset into training and testing sets using an 80:20 ratio.

## Machine Learning Model

The project uses the **Random Forest Regressor**, an ensemble learning algorithm that combines multiple decision trees to improve prediction accuracy and reduce overfitting.

### Why Random Forest?

* Handles non-linear relationships effectively.
* Works well with financial datasets.
* Reduces overfitting through ensemble learning.
* Provides stable and accurate predictions.
* Requires minimal feature scaling.

## Model Training

The dataset was divided into:

* Training Data: 80%
* Testing Data: 20%

The Random Forest model was trained using the training dataset and evaluated on unseen testing data.

## Model Evaluation

The model was evaluated using regression metrics including:

* R² Score
* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)

### Why Use R² Score?

The R² Score measures how well the model explains the variation in gold prices.

* R² = 1.0 indicates perfect prediction.
* R² close to 0 indicates poor prediction.

A high R² score indicates that the selected features effectively explain changes in gold prices and that the model generalizes well.

## Results

The trained model successfully learned the relationship between financial indicators and gold prices, producing accurate predictions on the test dataset. Model performance was assessed using R² Score, MAE, MSE, and RMSE, demonstrating good predictive capability for historical market data.

## Deployment

After training, the model was saved using Joblib and integrated into a Streamlit web application. The application allows users to input financial indicators (SPX, USO, SLV, and EUR/USD) and receive real-time gold price predictions through an interactive interface.

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Random Forest Regressor
* Joblib
* Jupyter Notebook
* Streamlit
* Git & GitHub

## Future Enhancements

* Integrate live financial market data using APIs.
* Compare multiple regression algorithms such as XGBoost, LightGBM, and Gradient Boosting.
* Perform hyperparameter tuning to improve model performance.
* Add historical trend visualization and prediction confidence intervals.
* Deploy the application on a cloud platform for public access.

## Conclusion

This project demonstrates the complete machine learning lifecycle, including data preprocessing, feature selection, model development, evaluation, deployment, and user interaction. It highlights the practical application of machine learning in financial forecasting and provides an accessible tool for predicting gold prices based on key market indicators.
