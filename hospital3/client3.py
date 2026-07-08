import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("dataset/diabetes.csv")

print("Dataset Loaded Successfully!")

# Split input and output
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Normalize input
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Preprocessing Completed!")

# Hospital 3 split
hospital3_X = X_scaled[512:768]
hospital3_y = y[512:768]

print("Hospital 3 Data Ready!")

# Train model
model3 = LogisticRegression(max_iter=1000)
model3.fit(hospital3_X, hospital3_y)

# Accuracy
pred3 = model3.predict(hospital3_X)
acc3 = accuracy_score(hospital3_y, pred3)

print("Hospital 3 Training Completed!")
print("Accuracy:", acc3)

# Extract weights
weights3 = model3.coef_

print("Weights Extracted Successfully!")
print(weights3)