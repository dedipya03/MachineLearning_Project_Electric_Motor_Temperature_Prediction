# 🚀 Electric Motor Temperature Prediction using Machine Learning

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Regression-orange)

---

## 📌 Project Overview

Electric motors are widely used in industrial applications. Overheating is one of the major causes of motor failure, leading to:

- ⚠️ Equipment damage  
- ⏳ Production downtime  
- 💰 Increased maintenance costs  
- 📉 Reduced operational efficiency  

This project uses **Machine Learning** to predict electric motor temperature based on operational parameters.  
It enables industries to adopt **predictive maintenance strategies** and prevent unexpected breakdowns.

---

## 🎯 Problem Statement

Traditional monitoring systems detect overheating only **after it occurs**.

The objective of this project is:

> To predict electric motor temperature in advance using operational data.

Early prediction improves reliability, reduces downtime, and optimizes maintenance planning.

---

## 📊 Dataset Information

The dataset contains normalized operational parameters of electric motors.

### 🔹 Input Features:
- Ambient temperature  
- Coolant temperature  
- Motor speed  
- Torque  
- Voltage components (u_d, u_q)  
- Current components (i_d, i_q)  

### 🔹 Target Variables:
- Stator winding temperature  
- Stator yoke temperature  
- Stator tooth temperature  

⚠️ Note: All values are **normalized** and do not directly represent actual °C values.

---

## ⚙️ Data Preprocessing

The following preprocessing steps were performed:

- ✔ Checked and handled missing values  
- ✔ Selected relevant input features  
- ✔ Maintained normalized scaling  
- ✔ Split dataset into:
  - 80% Training Data  
  - 20% Testing Data  

---

## 🤖 Machine Learning Models Used

The following regression models were trained and compared:

- 📈 Linear Regression  
- 🌳 Decision Tree Regressor  
- 📊 Support Vector Regressor  
- 🌲 Random Forest Regressor  

### ✅ Best Performing Model:
**Random Forest Regressor**

It achieved the highest R² score and lowest error metrics.

---

## 📈 Evaluation Metrics

Model performance was evaluated using:

- 📌 R² Score  
- 📌 Mean Absolute Error (MAE)  
- 📌 Mean Squared Error (MSE)  
- 📌 Root Mean Squared Error (RMSE)  

Random Forest provided the best overall performance among all models.

---

## 🏗️ System Architecture 

```
User Input
↓
Web Interface (HTML + Bootstrap)
↓
Flask Backend (app.py)
↓
Trained ML Model (Random Forest)
↓
Predicted Temperature Output
```

### Architecture Explanation

1. The user enters motor parameters in the web interface.
2. Flask backend collects input values.
3. The trained ML model processes the input.
4. The model predicts motor temperature.
5. The prediction result is displayed on the webpage.

---

## 🖥️ Web Application

The trained model was deployed using **Flask**.

### 🔹 Features:

- User-friendly interface  
- Input fields for motor parameters  
- Real-time prediction  
- Responsive design using Bootstrap  

Users can enter normalized values and instantly receive predicted motor temperature.

---

## 📷 Application Screenshots

### 🏠 Home Page

![Home Page](images/home.png)

---

### 📝 Input Page

![Input](images/input.png)

---

### 📊 Prediction Result

![Prediction Result](images/result.png)

---

## 🏗️ Architecture Diagram

![Architecture Diagram](images/architecture.png)

---

## 📂 Project Structure

```
ElectricMotorApp/
│
├── app.py
├── motor_model.pkl
├── scaler.pkl
├── requirements.txt
├── .gitignore
│
├── templates/
│ └── index.html
│
└── venv/
```

---

## 🚀 How to Run the Project

### 1️⃣ Navigate to Project Folder

cd ElectricMotorApp


### 2️⃣ Create Virtual Environment

python -m venv venv
venv\Scripts\activate

### 3️⃣  Install Dependencies

pip install -r requirements.txt

### 4️⃣ Run the Application

python app.py

Open in your browser:

http://127.0.0.1:5000/

---

## 📂 Repository Structure

- **ElectricMotorApp** → Flask Web Application
- **Project_Templates** → Project documentation phases
- **Electric_Motor_Temperature_Prediction.ipynb** → Model development notebook

---

## 💡 Real-World Applications

- 🏭 Industrial Manufacturing Units  
- 🚗 Electric Vehicles  
- ⚡ Power Generation Plants  
- 🔧 Predictive Maintenance Systems  

---

## 📌 Conclusion

This project demonstrates how Machine Learning can be applied to predict electric motor temperature and prevent overheating.

It helps:

- ✔ Reduce maintenance cost  
- ✔ Improve equipment reliability  
- ✔ Prevent unexpected breakdowns  
- ✔ Support predictive maintenance strategies  

---

## 👨‍💻 Developed By

**Divi Dedipya**  