from flask import Flask, request, render_template_string
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Cyber Threat Detector</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            color: white;
            text-align: center;
            padding: 40px;
        }
        .box {
            max-width: 500px;
            margin: auto;
            background: rgba(255,255,255,0.08);
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 0 20px rgba(0,0,0,0.3);
        }
        h1 {
            color: cyan;
        }
        input {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 10px;
            border: none;
            outline: none;
            font-size: 16px;
        }
        button {
            background: cyan;
            color: black;
            padding: 12px 25px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            font-weight: bold;
        }
        button:hover {
            background: #00cccc;
        }
        .result {
            margin-top: 20px;
            font-size: 22px;
            font-weight: bold;
        }
        .safe {
            color: lightgreen;
        }
        .danger {
            color: red;
        }
    </style>
</head>
<body>
    <div class="box">
        <h1>🛡 AI Cyber Threat Detector</h1>
        <p>Enter user login details to detect suspicious activity</p>

        <form method="POST" action="/predict">
            <input type="number" name="login_attempts" placeholder="Login Attempts" required><br>
            <input type="number" name="failed_logins" placeholder="Failed Logins" required><br>
            <input type="number" name="session_duration" placeholder="Session Duration (minutes)" required><br>
            <input type="number" name="ip_score" placeholder="IP Reputation Score" required><br>
            <input type="number" name="odd_time" placeholder="Odd Time Login (0 or 1)" required><br>
            <input type="number" name="data_usage" placeholder="Data Usage (MB)" required><br>
            <button type="submit">Check Threat</button>
        </form>

        {% if result %}
            <div class="result {{ color }}">
                {{ result }}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/predict", methods=["POST"])
def predict():
    login_attempts = int(request.form["login_attempts"])
    failed_logins = int(request.form["failed_logins"])
    session_duration = int(request.form["session_duration"])
    ip_score = int(request.form["ip_score"])
    odd_time = int(request.form["odd_time"])
    data_usage = int(request.form["data_usage"])

    data = [[login_attempts, failed_logins, session_duration, ip_score, odd_time, data_usage]]
    prediction = model.predict(data)[0]

    if prediction == 1:
        result = "⚠ Threat Detected! Suspicious Login Activity"
        color = "danger"
    else:
        result = "✅ Safe Activity Detected"
        color = "safe"

    return render_template_string(HTML_PAGE, result=result, color=color)

if __name__ == "__main__":
    app.run(debug=True)
