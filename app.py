from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("phishing_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    url = request.form["url"]

    # Sample features for testing
    features = [[
        1,1,1,1,1,-1,0,1,-1,1,
        1,-1,1,0,-1,1,-1,1,0,1,
        1,1,-1,-1,0,-1,1,0,1,-1
    ]]

    prediction = model.predict(features)

    if prediction[0] == -1:
        result = "Legitimate Website"
    else:
        result = "Phishing Website"

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
