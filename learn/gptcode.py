from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
import json
import os

app = FastAPI()

DATA_FILE = "patients.json"


# --- Helper functions ---
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# --- Model ---
class Patient(BaseModel):
    id: Annotated[str, Field(..., description='Patient ID', examples=['P1', 'P2'])]
    name: Annotated[str, Field(..., description='Patient name')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of patient')]
    gender: Annotated[str, Literal['male', 'female', 'others']]
    height: Annotated[float, Field(..., gt=0, description='Height in meters')]
    weight: Annotated[float, Field(..., gt=0, description='Weight in kg')]

    # @computed_field
    # @property
    # def bmi(self) -> float:
    #     return round(self.weight / (self.height ** 2), 2)

    # @computed_field
    # @property
    # def verdict(self) -> str:
    #     if self.bmi < 18.5:
    #         return "Underweight"
    #     elif self.bmi < 25:
    #         return "Normal"
    #     else:
    #         return "Overweight"


# --- Endpoint ---
@app.post("/patients/")
def create_patient(patient: Patient):
    print(patient)
    data = load_data()
    data.append(patient.model_dump())
    save_data(data)
    return {"message": "Patient record created", "patient": patient}


@app.get("/patients/")
def get_patients():
    return load_data()


@app.get("/patients/{patient_id}")
def get_patient(patient_id: str):
    data = load_data()
    for patient in data:
        if patient["id"] == patient_id:
            return patient
    return {"error": "Patient not found"}
