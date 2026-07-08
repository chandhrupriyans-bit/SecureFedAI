from fastapi import FastAPI
import pandas as pd

app = FastAPI()

data = pd.read_csv("dataset/diabetes.csv")


@app.get("/")
def home():
    return {"message": "SecureFedAI API Running"}


@app.get("/system-overview")
def system_overview():
    return {
        "patients": len(data),
        "features": len(data.columns) - 1,
        "hospitals": 3,
        "security": 98
    }


@app.get("/accuracy")
def accuracy():
    return {
        "hospital1": 75.78,
        "hospital2": 77.34,
        "hospital3": 80.86
    }


@app.get("/weights")
def weights():
    return {
        "global_weights": [
            0.4015, 1.1234, -0.2823, -0.0111,
            -0.1067, 0.6913, 0.3295, 0.2283
        ]
    }