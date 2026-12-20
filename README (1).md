# 🏡 House Price Prediction System using Artificial Neural Network (ANN)

A professional Machine Learning web application that predicts the estimated price of a house based on different property features. The project is developed using an Artificial Neural Network (ANN) and deployed with Streamlit to provide real-time predictions through an interactive web interface.

---

# 📖 Project Overview

House prices depend on several factors such as area, number of bedrooms, bathrooms, floors, construction year, garage availability, property condition, and location.

This project uses an Artificial Neural Network (ANN) to learn the relationship between these property features and house prices. Users can enter house details through a Streamlit web application and instantly receive the predicted house price.

The project demonstrates a complete Machine Learning workflow, from data preprocessing to deployment.

---

# 🎯 Objective

The main objective of this project is to build a regression model capable of predicting house prices accurately using historical housing data.

---

# ✨ Features

- Modern Streamlit Web Application
- Real-time House Price Prediction
- Artificial Neural Network (ANN) Model
- Data Preprocessing
- One-Hot Encoding
- Feature Scaling using MinMaxScaler
- Clean and User-Friendly Interface
- Fast Predictions

---

# 📊 Dataset Features

The model is trained using the following input features.

| Feature | Description |
|----------|-------------|
| Area | Total house area |
| Bedrooms | Number of bedrooms |
| Bathrooms | Number of bathrooms |
| Floors | Number of floors |
| YearBuilt | Construction year |
| Garage | Garage availability |
| Condition | Excellent, Good, Fair or Poor |
| Location | Downtown, Rural, Suburban or Urban |

### Target Variable

**Price**

---

# 🧠 Machine Learning Model

**Model Used**

Artificial Neural Network (ANN)

The model was built using TensorFlow/Keras and trained on processed housing data.

---

# ⚙️ Data Preprocessing

The following preprocessing techniques were applied before training the model.

- Handling Missing Values
- Removing Duplicates
- Data Cleaning
- One-Hot Encoding
- Feature Scaling using MinMaxScaler
- Train-Test Split

---

# 🛠 Technologies Used

## Programming Language

- Python

## Libraries

- TensorFlow
- Keras
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib

---

# 📂 Project Structure

```
House_Price_Prediction/
│
├── app.py
├── README.md
├── requirements.txt
├── house_price_model.keras
├── scaler.pkl
├── House_Price_Prediction.ipynb
└── dataset.csv
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/your-username/House-Price-Prediction.git
```

Move to the project folder

```bash
cd House-Price-Prediction
```

Install the required libraries

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📈 Machine Learning Workflow

- Data Collection
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- ANN Model Training
- Model Evaluation
- Model Saving
- Streamlit Deployment

---



# 🔮 Future Improvements

- Improve model accuracy through hyperparameter tuning.
- Compare ANN with other regression algorithms.
- Deploy the application on Streamlit Cloud.
- Add interactive charts and analytics.
- Add prediction history.
- Improve UI with advanced dashboards.

---

# 📚 Learning Outcomes

This project helped me gain practical experience in:

- Data Cleaning
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- Artificial Neural Networks
- Regression Problems
- Streamlit Deployment
- End-to-End Machine Learning Projects

---

# 👨‍💻 Author

**Sohail Ahmed**

Aspiring Machine Learning & AI Engineer

Currently learning Machine Learning, Deep Learning, Computer Vision, NLP, and building real-world AI applications.

---

⭐ If you like this project, consider giving it a star.