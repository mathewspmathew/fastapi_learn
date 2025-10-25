from fastapi import FastAPI, Path, HTTPException
import json

app = FastAPI()

def load_data():
    with open('items.json') as file:
        data = json.load(file)
        return data
    
# print(load_data())

@app.get('/items/{item_id}')
def items(item_id : int = Path(...,description='item id in the store',example='1')):
    data = load_data()
    for i in data:
        if i["item_id"] == item_id:
            return i
    # return {'error':'id not found'}
    raise HTTPException(status_code = 404, detail='the item not found')
    