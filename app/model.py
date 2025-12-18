# app/model.py

import os
import pickle
import numpy as np
import pandas as pd
from app.schemas import ShoppingData

# Load the trained model from the root directory
#MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model.pkl")

#MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model.pkl")

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model.pkl")

#MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")


with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# Prediction function
def predict_revenue(data: ShoppingData) -> bool:
    df = pd.DataFrame([data.dict()])
    visitor_mapping = {
        "Returning_Visitor": 1,
        "New_Visitor": 0,
        "Other": 0
    }
    df["VisitorType"] = df["VisitorType"].map(visitor_mapping)

    input_data = np.array([[ 
        df["Administrative"].iloc[0],
        df["Administrative_Duration"].iloc[0],
        df["Informational"].iloc[0],
        df["Informational_Duration"].iloc[0],
        df["ProductRelated"].iloc[0],
        df["ProductRelated_Duration"].iloc[0],
        df["BounceRates"].iloc[0],
        df["ExitRates"].iloc[0],
        df["PageValues"].iloc[0],
        df["SpecialDay"].iloc[0],
        df["Month"].iloc[0],
        df["OperatingSystems"].iloc[0],
        df["Browser"].iloc[0],
        df["Region"].iloc[0],
        df["TrafficType"].iloc[0],
        df["VisitorType"].iloc[0],
        df["Weekend"].iloc[0]
    ]])

    return bool(model.predict(input_data)[0])
