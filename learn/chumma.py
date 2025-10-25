from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

def load_data():
    if not os.path.exists('patient.json'):
        return []
    with open('patient.json','r') as f:
        return json.load(f)

def save_data(data):
    with open('patient.json','w') as f:
        json.dump(data,f, indent=4)
        
class Patient(BaseModel):
    
    id: str
    name : str
    age: int
    gender: str
    
    
# @app.post('/patients/{patient_id}')
# async def create_patient(
#     patient_id: str,
#     city: str = 'Unknown',
#     patient: Patient=None,
# ):
#     return {'path_param': patient_id, 'query_param':city,
#             'body_data': patient.model_dump() if patient else {},
#             'message': f"Patient {patient.name} from {city} created successfully!"
#             }

@app.post('/patients/')
def create_patient(patient:Patient):
    data = load_data()
    
    for p in data:
        if p['id'] == patient.id:
            return{'error':'patient id already exists'}
    data.append(patient.model_dump())
    save_data(data)
    return {'message':f'new patient added: {patient} '}

@app.get("/patients/")
def get_patients():
    data = load_data()
    return {'patients':data}

@app.get('/patients/{patient_id}')
def get_patient_byid(patient_id:str):
    data = load_data()
    for p in data:
        if p['id'] == patient_id:
            return {'message':p}
    raise HTTPException(status_code=404,detail='patient id not found')

@app.put('/patients/{patient_id}')
def update_patient(patient_id: str, updated_patient: Patient):
    data = load_data()
    for i,patient in enumerate(data):
        if patient['id'] == patient_id:
            data[i] = updated_patient.model_dump()
            save_data(data)
            return{'message':'updated successfully'}
    return {'error':'patient not found'}
            
@app.delete('/patients/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()
    new_data = [p for p in data if p['id'] != patient_id]
    if len(new_data) == len(data):
        return HTTPException(status_code=404,detail='patient not found')
    else:
        save_data(new_data)
        return{'message':'deleted the patient'}