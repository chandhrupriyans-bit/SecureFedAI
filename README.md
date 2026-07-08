SecureFedAI

A Federated Learning Framework with Homomorphic Encryption for Privacy-Preserving Healthcare AI

Introduction

SecureFedAI is an AI-based healthcare project developed to protect patient privacy while training machine learning models. Normally, hospitals need to share patient data to build accurate AI models, which creates privacy and security issues. This project solves that problem by using Federated Learning and Homomorphic Encryption. Instead of sending patient records to a central server, each hospital trains the model locally and only shares encrypted model updates. This helps maintain data privacy while improving the overall model.

Problem Statement

Healthcare organizations cannot easily share sensitive patient data because of privacy and security concerns. This makes it difficult to build accurate AI models using data from multiple hospitals. SecureFedAI solves this problem by allowing hospitals to collaborate without sharing patient information.

Objectives

• Protect patient privacy during AI model training.
• Enable multiple hospitals to collaborate securely.
• Use Federated Learning for distributed training.
• Apply Homomorphic Encryption for secure communication.
• Predict diabetes risk without exposing patient data.

Technologies Used

• Python
• FastAPI
• Streamlit
• Pandas
• Scikit-learn
• MongoDB
• Federated Learning
• Homomorphic Encryption

Project Structure

api/
dashboard/
dataset/
hospital1/
hospital2/
hospital3/
server/
backend_data.py
main.py

Working Process

1. Load the diabetes dataset.
2. Divide the dataset among three hospitals.
3. Each hospital trains its local model.
4. Encrypt the model parameters.
5. Send encrypted parameters to the central server.
6. Aggregate all updates into a global model.
7. Use the global model to predict diabetes risk.

Features

• Privacy-preserving AI
• Federated Learning
• Secure model aggregation
• Diabetes prediction
• Multi-hospital simulation
• Interactive dashboard

AI Safety Relevance

This project demonstrates how AI systems can be developed while protecting sensitive healthcare data. By combining Federated Learning and Homomorphic Encryption, SecureFedAI supports responsible AI development without exposing patient information.

Future Improvements

• Add more hospitals.
• Improve encryption efficiency.
• Support real-time federated learning.
• Deploy the system on cloud platforms.
• Extend the project to other healthcare datasets.

Author

Chandhru Priyan S

Bachelor of Artificial Intelligence and Data Science
