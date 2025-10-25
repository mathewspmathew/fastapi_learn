from pydantic import BaseModel, Field, EmailStr, AnyUrl
from typing import Optional
# we have Annotation also

# from fastapi import FastAPI

# app = FastAPI()

class Item(BaseModel):
    name : str = Field(min_length=3,title='Name of the item',description='give it more than 2 characters')
    email : EmailStr
    website:Optional[ AnyUrl] = None
    price : float = Field(..., gt= 0,lt= 1000)
    quantity : int = Field(..., gt= 1)
    in_stock : bool
    
# @app.post('/items')
def add_item(item : Item):
    return {'message': 'item created successfully', 'item is ':item}

# @app.get('/item_update')
def update_item(item: Item):
    print(item.name)
    print(item.price)
    print('updated')
    
# data = {'name':'Milky Bar','price':45,'in_stock':False}
data = {'name': 'a','email':'a@gmail.com','price':23,'quantity':2,'in_stock':True}

item1 = Item(**data)

update_item(item1)