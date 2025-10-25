from fastapi import FastAPI
from model import Icecream

app = FastAPI(
    title='An Icecrem inventory application',
    description='We can do CRUD operations',
    version="1.0.0",)

items = [
    Icecream(id=10,name='Butterscotch',price=40, available=True),
    Icecream(id=11, name= 'Chocolate', price=50, available=False)
]

@app.get("/items",
         description= 'It returns all the stuff',
         )
def get_items():
    return items
