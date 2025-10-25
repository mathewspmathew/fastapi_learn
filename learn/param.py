from fastapi import FastAPI

app = FastAPI()

@app.get('/about/{person_id}')
def about(person_id : int):
    return {'message':f'this is about: {person_id}'}

@app.get('/search')
def search_items(itemno : int, name : str):
    return {'message': f'this is the item {itemno}, {name}'}