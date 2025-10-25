from fastapi import FastAPI
from model import Icecream
from typing import List
import json
import os

app = FastAPI(title='Icecream container')

file_path = 'icecream_inventory.json'

def get_data():
    if os.path.exists(file_path):
        with open(file_path,'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                return []
            return [Icecream(**item) for item in data]
    return []    

def save_data(items:List[Icecream]):
    with open(file_path, 'w') as f:
        json.dump([i.model_dump() for i in items],f)
    
@app.get('/items')
def get_items():
    data = get_data()
    return data

@app.get('/items/{item_id}')
def get_item(item_id: int):
    data = get_data()
    for i in data:
        if i.id == item_id:
            return {'message':f'item is : {i}'}
    return {'message':'item not found'}

@app.post('/items')
def add_items(item: Icecream):
    data = get_data()
    for i in data:
        if i.id == item.id:
            return {'message':'same id not possible'}
    data.append(item)
    save_data(data)
    return {'message':'new data added'}

@app.put('/items/{item_id}')
def update_item(item_id: int, item: Icecream):
    data = get_data()
    for i in range(len(data)):
        if data[i].id == item_id:
            data[i] = item
            save_data(data)
            return {'message':'item updated'}
    return{'message':'item not found'}

@app.delete('/item/{item_id}')
def delete(item_id: int):
    data = get_data()
    for i in range(len(data)):
        if data[i].id == item_id:
            del data[i]
            save_data(data)
            return {'message':'deleted successfully'}
    return {'message':'not item found'}

