from fastapi import FastAPI
from pydantic import BaseModel,Field, computed_field
from typing import Annotated, Literal

class Patient(BaseModel):
    id: Annotated[str, Field(..., description='patient id',examples=['P1','P2'])]
    name: Annotated[str, Field(..., description='patient name')]
    age: Annotated[str, Field(...,gt=0,lt=120, description='age of patient')]
    gender: Annotated[str, Literal['male','female','others'],Field(..., description='Gender of the patient')]
    
    
    # @computed_field
    # @property
    # def bmi(self) -> float:
    #     bmi = round(self.weight/(self.height**2),2)
    #     return bmi
    
    # @computed_field
    # @property
    # def verdict(self) -> str:
    #     if self.bmi < 18.5:
    #         return 'Underweight'
    #     elif self.bmi < 30:
    #         return 'Normal'
    #     else:
    #         return 'Obese'