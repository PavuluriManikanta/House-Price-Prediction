# README.md

## 🏠 House Price Prediction

A machine learning web application that predicts the price of a house based on input features such as location, area, number of bedrooms, bathrooms, and other relevant property details.

## 📌 Project Overview

The **House Price Prediction** project uses machine learning to estimate house prices from historical housing data. A Flask web application provides a simple interface where users can enter house details and receive a predicted price.

## 🚀 Features

* Predict house prices using machine learning
* Simple and user-friendly web interface
* Flask-based backend
* Data preprocessing and model prediction
* Real-time prediction through the web application

## 🛠️ Technologies Used

* **Python**
* **Flask**
* **Machine Learning**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **HTML**
* **CSS**
* **JavaScript**

## 📂 Project Structure

```text
House Price Prediction/
│
└── house price prediction/
    │
    ├── app.py
    ├── model.pkl
    ├── templates/
    │   └── index.html
    ├── static/
    │   └── style.css
    ├── dataset.csv
    └── README.md
```

> The exact files may differ depending on your project.

## ⚙️ Installation

### 1. Clone or download the project

Open PowerShell and navigate to the project folder:

```powershell
cd "C:\Users\pavul\OneDrive\문서\projects\House Price Prediction\house price prediction"
```

### 2. Install required packages

```powershell
pip install flask pandas numpy scikit-learn
```

If your project has a `requirements.txt` file, use:

```powershell
pip install -r requirements.txt
```

### 3. Run the application

```powershell
python app.py
```

You should see something similar to:

```text
* Running on http://127.0.0.1:5000
```

### 4. Open in browser

Go to:

```text
http://127.0.0.1:5000
```

## 🧠 How It Works

1. Historical house-price data is collected.
2. The dataset is cleaned and preprocessed.
3. Relevant features are selected.
4. A machine learning model is trained using the data.
5. The trained model is saved for future predictions.
6. The Flask application loads the trained model.
7. The user enters house details.
8. The model predicts the estimated house price.
9. The predicted price is displayed on the webpage.

## 📊 Machine Learning

The project can use regression algorithms such as:

* Linear Regression
* Decision Tree Regression
* Random Forest Regression

The model predicts a **continuous numerical value**, which makes this a **regression problem**.

## 💻 Example

**Input:**

```text
Area: 1500 sq.ft
Bedrooms: 3
Bathrooms: 2
Location: Hyderabad
```

**Output:**

```text
Predicted House Price: ₹XX,XX,XXX
```

The actual output depends on the trained model and dataset.

## 🔮 Future Improvements

* Improve model accuracy with better feature engineering
* Add more housing features
* Compare multiple machine learning algorithms
* Add data visualizations
* Deploy the application online
* Add an interactive map for location-based predictions

## 👨‍💻 Author

**Manikanta Pavuluri**

B.Tech Computer Science Engineering
Interested in Artificial Intelligence, Machine Learning, and Software Development.
