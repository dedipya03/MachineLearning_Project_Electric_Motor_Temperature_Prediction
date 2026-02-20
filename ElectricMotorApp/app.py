from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

model = pickle.load(open("motor_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    try:
        input_features = [float(x) for x in request.form.values()]
        final_input = scaler.transform([input_features])
        prediction = model.predict(final_input)

        return render_template("index.html",
                               prediction_text=f"Predicted Motor Temperature: {prediction[0]:.2f} °C")

    except:
        return render_template("index.html",
                               prediction_text="Invalid Input! Please enter valid values.")

if __name__ == "__main__":
    app.run(debug=True)
