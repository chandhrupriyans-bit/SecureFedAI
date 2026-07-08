import tenseal as ts
import numpy as np

# Hospital weights (from clients)
weights1 = np.array([0.4191951, 0.93136288, -0.08811471, 0.01438386, -0.12416822, 0.56941126, 0.41161379, 0.20033877])

weights2 = np.array([0.37618459, 0.88578903, -0.27859268, -0.01951969, -0.12807344, 0.8546023, 0.16708378, -0.01007427])

weights3 = np.array([0.40925347, 1.55327073, -0.48037141, -0.02830486, -0.06793075, 0.64997001, 0.41001045, 0.49478331])

print("Weights Received from Hospitals!")

# Create encryption context
context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)

context.global_scale = 2**40
context.generate_galois_keys()

print("Encryption Context Created!")

# Encrypt weights
encrypted_w1 = ts.ckks_vector(context, weights1)
encrypted_w2 = ts.ckks_vector(context, weights2)
encrypted_w3 = ts.ckks_vector(context, weights3)

print("Weights Encrypted Successfully!")

# Federated Aggregation
aggregated_weights = encrypted_w1 + encrypted_w2 + encrypted_w3
aggregated_weights = aggregated_weights * (1/3)

print("Federated Aggregation Completed!")

# Decrypt global weights
global_weights = aggregated_weights.decrypt()

print("\nGlobal Model Weights:")
print(global_weights)