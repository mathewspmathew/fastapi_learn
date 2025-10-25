from fastapi import FastAPI,Path, HTTPException
from model import Icecream
from typing import List
import json
import os

app = FastAPI(title='Icecream container',
            description="A simple API to manage product inventory with FastAPI and a JSON file as storage.",)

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
    
@app.get('/items',
         response_model=List(Icecream),
         summary="Get all products",
    description="Fetch a list of all available products in the inventory.",
         )
def get_items():
    data = get_data()
    return data


@app.get('/items/{item_id}',
         summary="Get a product by ID",
    description="Retrieve details of a specific product using its unique ID.",
)
def get_item(item_id: int = Path(...,description="The unique ID of the product", example=1)):
    data = get_data()
    for i in data:
        if i.id == item_id:
            return {'message':f'item is : {i}'}
    raise HTTPException(status_code=404,detail='item not found')


@app.post('/items')
def add_items(item: Icecream,
              summary="Add a new product",
    description="Add a new product to the inventory if the ID does not already exist.",):
    data = get_data()
    for i in data:
        if i.id == item.id:
            raise HTTPException(status_code=400,detail='item not found') 
    data.append(item)
    save_data(data)
    return {'message':'new data added'}

@app.put('/items/{item_id}',
         description="Update details of an existing product using its ID.",
)
def update_item(item_id: int=Path(..., description="The unique ID of the product to update", example=1), item: Icecream = None):
    data = get_data()
    for i in range(len(data)):
        if data[i].id == item_id:
            data[i] = item
            save_data(data)
            return {'message':'item updated'}
    raise HTTPException(status_code=404,detail='item not found')

@app.delete('/item/{item_id}')
def delete(item_id: int):
    data = get_data()
    for i in range(len(data)):
        if data[i].id == item_id:
            del data[i]
            save_data(data)
            return {'message':'deleted successfully'}
    raise HTTPException(status_code=404,detail='item not found')

