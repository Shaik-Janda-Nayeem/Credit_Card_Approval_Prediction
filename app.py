from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        features = []

        # Read V1 to V28
        for i in range(1, 29):
            features.append(float(request.form[f"V{i}"]))

        # Read Amount
        features.append(float(request.form["Amount"]))

        prediction = model.predict([features])

        if prediction[0] == 1:
            result = "Fraud Transaction"
        else:
            result = "Normal Transaction"

        return render_template("index.html", prediction=result)

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=True)