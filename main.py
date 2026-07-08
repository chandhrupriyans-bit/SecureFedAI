import pandas as pd
import tenseal as ts
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("dataset/diabetes.csv")

# Split input and output
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Normalize input
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split into 3 hospitals
hospital1_X = X_scaled[:256]
hospital1_y = y[:256]

hospital2_X = X_scaled[256:512]
hospital2_y = y[256:512]

hospital3_X = X_scaled[512:768]
hospital3_y = y[512:768]

print("Hospital Data Split Completed!")

# Train Hospital 1
model1 = LogisticRegression(max_iter=1000)
model1.fit(hospital1_X, hospital1_y)
pred1 = model1.predict(hospital1_X)
acc1 = accuracy_score(hospital1_y, pred1)

# Train Hospital 2
model2 = LogisticRegression(max_iter=1000)
model2.fit(hospital2_X, hospital2_y)
pred2 = model2.predict(hospital2_X)
acc2 = accuracy_score(hospital2_y, pred2)

# Train Hospital 3
model3 = LogisticRegression(max_iter=1000)
model3.fit(hospital3_X, hospital3_y)
pred3 = model3.predict(hospital3_X)
acc3 = accuracy_score(hospital3_y, pred3)

print("\nLocal Training Completed!")
print("Hospital 1 Accuracy:", acc1)
print("Hospital 2 Accuracy:", acc2)
print("Hospital 3 Accuracy:", acc3)
# Extract weights
weights1 = model1.coef_
weights2 = model2.coef_
weights3 = model3.coef_

print("\nWeights Extracted Successfully!")
print("Hospital 1 Weights:", weights1)
print("Hospital 2 Weights:", weights2)
print("Hospital 3 Weights:", weights3)
# Create encryption context
context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)

context.global_scale = 2**40
context.generate_galois_keys()

# Encrypt weights
encrypted_w1 = ts.ckks_vector(context, weights1.flatten())
encrypted_w2 = ts.ckks_vector(context, weights2.flatten())
encrypted_w3 = ts.ckks_vector(context, weights3.flatten())

print("\nEncryption Completed Successfully!")
print("Hospital 1 Weights Encrypted")
print("Hospital 2 Weights Encrypted")
print("Hospital 3 Weights Encrypted")
# Federated Aggregation
aggregated_weights = encrypted_w1 + encrypted_w2 + encrypted_w3
aggregated_weights = aggregated_weights * (1/3)

print("\nFederated Aggregation Completed!")
global_weights = aggregated_weights.decrypt()

print("\nGlobal Model Weights:")
print(global_weights)
# Sample patient data (scaled example)
sample_patient = X_scaled[0]

# Prediction score using global weights
prediction_score = sum(sample_patient * global_weights)

print("\nPrediction Score:", prediction_score)

if prediction_score > 0:
    print("Prediction: Diabetes")
else:
    print("Prediction: No Diabetes")