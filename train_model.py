import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# CSV read
data = pd.read_csv("cyber_data.csv")

# Input and output
X = data[["login_attempts", "failed_logins", "session_duration", "ip_score", "odd_time", "data_usage"]]
y = data["threat"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained successfully!")
