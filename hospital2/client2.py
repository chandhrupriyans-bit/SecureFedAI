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

# Hospital 2 split
hospital2_X = X_scaled[256:512]
hospital2_y = y[256:512]

print("Hospital 2 Data Ready!")

# Train model
model2 = LogisticRegression(max_iter=1000)
model2.fit(hospital2_X, hospital2_y)

# Accuracy
pred2 = model2.predict(hospital2_X)
acc2 = accuracy_score(hospital2_y, pred2)

print("Hospital 2 Training Completed!")
print("Accuracy:", acc2)

# Extract weights
weights2 = model2.coef_

print("Weights Extracted Successfully!")
print(weights2)