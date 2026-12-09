from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Stock Market Application"

@app.route("/stocks")
def stocks():
    return {
        "TCS": 3500,
        "INFY": 1500,
        "RELIANCE": 1400
    }

app.run(host="0.0.0.0", port=5000)
